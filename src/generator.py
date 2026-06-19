# src/generator.py
import os
import json
import time
from google import genai
from google.genai import types
from dotenv import load_dotenv

# Import our custom modules
from classifier import classify_customer_persona
from rag_pipeline import LocalRAGPipeline
from escalator import generate_handoff_summary

load_dotenv()

class AdaptiveAgent:
    def __init__(self):
        print("Initializing Adaptive Agent (Loading Local Vector DB & Cache...)")
        self.rag = LocalRAGPipeline()
        self.client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY", ""))
        self.confidence_threshold = 0.20 
        
        # --- NEW: INITIALIZE SEMANTIC CACHE ---
        # We create a separate collection in ChromaDB just for caching past answers
        self.cache_collection = self.rag.chroma_client.get_or_create_collection(name="llm_semantic_cache")
        # How similar does a new query need to be to an old query to trigger a cache hit?
        self.cache_similarity_threshold = 0.95 

    def check_cache(self, user_query: str) -> dict | None:
        """
        Checks if a semantically identical query has been asked before.
        Returns the cached JSON response if found, otherwise returns None.
        """
        # 1. Embed the incoming query
        query_vector = self.rag.get_embedding(user_query)
        
        # 2. Search the cache database
        results = self.cache_collection.query(
            query_embeddings=[query_vector],
            n_results=1
        )
        
        # 3. If we have a result, check how similar it is
        if results and results['documents'] and len(results['documents'][0]) > 0:
            distance = results['distances'][0][0] if results['distances'] else 1.0
            similarity_score = max(0.0, 1.0 - distance)
            
            if similarity_score >= self.cache_similarity_threshold:
                print(f"--- [CACHE HIT] Found a matching previous query! (Similarity: {similarity_score:.2f}) ---")
                # The response was stored as a stringified JSON in the document
                return json.loads(results['documents'][0][0])
                
        return None

    def save_to_cache(self, user_query: str, final_response: dict):
        """Saves a successfully generated response to the Semantic Cache."""
        query_vector = self.rag.get_embedding(user_query)
        # We use a timestamp for a unique ID
        chunk_id = f"cache_{int(time.time() * 1000)}"
        
        # Store the entire final_response dictionary as a JSON string
        self.cache_collection.upsert(
            ids=[chunk_id],
            embeddings=[query_vector],
            metadatas=[{"original_query": user_query}],
            documents=[json.dumps(final_response)]
        )

    def generate_response(self, user_query: str) -> dict:
        """The main orchestration loop with Caching."""
        
        # --- 1. CHECK CACHE FIRST ---
        cached_result = self.check_cache(user_query)
        if cached_result:
            return cached_result
            
        print("--- [CACHE MISS] Calling Gemini to generate a new response ---")
        
        # 2. Classify the user
        classification = classify_customer_persona(user_query)
        persona = classification["persona"]
        
        # 3. Retrieve relevant docs from ChromaDB
        context_chunks = self.rag.retrieve_context(user_query, top_k=3)
        
        # 4. Check for Escalation (Low Confidence)
        best_score = max([chunk["score"] for chunk in context_chunks]) if context_chunks else 0.0
        
        if best_score < self.confidence_threshold or len(context_chunks) == 0:
            escalation_reason = f"Retrieval confidence ({best_score:.2f}) fell below the required threshold ({self.confidence_threshold})."
            handoff_json = generate_handoff_summary(user_query, persona, context_chunks, escalation_reason)
            
            final_response = {
                "escalated": True,
                "persona": persona,
                "response": "I apologize, but I need to escalate this highly specific request to a Senior Human Agent to ensure you get the most accurate support.",
                "context_used": [],
                "handoff_summary": handoff_json
            }
            
            # Save the escalation to cache too!
            self.save_to_cache(user_query, final_response)
            return final_response

        # 5. Select Persona Prompt
        if persona == "Technical Expert":
            persona_instructions = (
                "You are a Senior Systems Engineer. Provide clear root-cause analysis, "
                "configuration specifications, and precise API pathways or code blocks. "
                "Keep technical descriptions exact and structured."
            )
        elif persona == "Frustrated User":
            persona_instructions = (
                "You are a deeply empathetic, reassuring Customer Care Specialist. "
                "Begin with a warm, genuine validation of their difficulty. Use straightforward, "
                "reassuring, and simple action-oriented bullet steps. Avoid confusing jargon."
            )
        else:  # Business Executive
            persona_instructions = (
                "You are a concise Client Relations Director. Focus on direct business outcomes, "
                "impact summaries, and timelines for resolution. Keep responses extremely "
                "brief, professional, and skip unnecessary configuration details."
            )

        # 6. Assemble context block
        context_text = "\n\n".join([f"Source [{c['source']}]: {c['text']}" for c in context_chunks])

        full_system_prompt = (
            f"{persona_instructions}\n\n"
            "CRITICAL RULES:\n"
            "- Base your response ONLY on the provided factual context documents below.\n"
            "- Do not hallucinate or assume facts not found in the documents.\n"
            "- Do not mention that you are an AI or that you are reading from documents.\n\n"
            f"FACTUAL CONTEXT DOCUMENTS:\n{context_text}"
        )

        # 7. Generate Final Response via Gemini (WITH GRACEFUL FALLBACK)
        try:
            response = self.client.models.generate_content(
                model='gemini-2.5-flash',
                contents=user_query,
                config=types.GenerateContentConfig(
                    system_instruction=full_system_prompt,
                    temperature=0.2
                )
            )
            
            final_response = {
                "escalated": False,
                "persona": persona,
                "response": response.text,
                "context_used": [c['source'] for c in context_chunks]
            }
            
        except Exception as e:
            print(f"--- [API ERROR] Gemini Generation Failed: {e} ---")
            
            # THE GRACEFUL FALLBACK: Automatically escalate if the LLM crashes
            final_response = {
                "escalated": True,
                "persona": persona,
                "response": "I sincerely apologize, but our AI systems are currently experiencing high traffic or undergoing maintenance. I am escalating your ticket directly to our Human Support Team who will assist you shortly.",
                "context_used": [],
                "handoff_summary": json.dumps({
                    "status": "SYSTEM_OUTAGE_ESCALATION",
                    "original_issue": user_query,
                    "error_log": str(e)
                }, indent=4)
            }

        # --- 8. SAVE NEW RESPONSE TO CACHE ---
        self.save_to_cache(user_query, final_response)
        
        return final_response

# # --- SPRINT 2 & 3 GENERATOR TEST RUNNER ---
# if __name__ == "__main__":
#     agent = AdaptiveAgent()
    
#     test_queries = [
#         "How do I reset my password? I am so annoyed right now, I need to get in!",
#         "What are the header parameter requirements for your bearer token auth implementation?",
#         # Ask the exact same question again to test the cache!
#         "How do I reset my password? I am so annoyed right now, I need to get in!", 
#     ]
    
#     for query in test_queries:
#         print(f"\n{'='*50}\nUSER: {query}")
#         result = agent.generate_response(query)
#         print(f"DETECTED PERSONA: {result['persona']}")
#         print(f"ESCALATED: {result['escalated']}")
#         print(f"RESPONSE:\n{result['response'][:150]}...") # Truncated for readability
        
#         if result['escalated'] and 'handoff_summary' in result:
#             print("\n--- GENERATED HANDOFF JSON ---")
#             print(result['handoff_summary'])