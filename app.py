# app.py
import streamlit as st
import json
import os
import sys

# Ensure the src directory is in the path so we can import our modules
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from generator import AdaptiveAgent

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="SaaS Product Support AI", page_icon="🤖", layout="wide")

st.title("🤖 Persona-Adaptive Support Agent")
st.markdown("Welcome to the SaaS Support Portal. How can I help you today?")

# --- SIDEBAR CONTROLS ---
with st.sidebar:
    st.header("⚙️ Agent Settings")
    st.write("Adjust the parameters below to test the agent's behavior.")
    
    # Let the reviewer change the escalation threshold
    new_threshold = st.slider(
        "Escalation Confidence Threshold", 
        min_value=0.0, 
        max_value=1.0, 
        value=0.20, 
        step=0.05,
        help="If the highest chunk similarity score is below this number, the agent escalates to a human."
    )
    
    # Update the agent's threshold if it's already initialized
    if "agent" in st.session_state:
        st.session_state.agent.confidence_threshold = new_threshold
        
    st.divider()
    
    # Let the reviewer clear the chat AND the cache
    if st.button("🗑️ Hard Reset (Clear Cache)"):
        st.session_state.messages = []
        if "agent" in st.session_state:
            # Wipe the local semantic cache database so settings apply to repeated questions!
            st.session_state.agent.rag.chroma_client.delete_collection("llm_semantic_cache")
            st.session_state.agent.cache_collection = st.session_state.agent.rag.chroma_client.get_or_create_collection(name="llm_semantic_cache")
        st.rerun()

# --- INITIALIZE SESSION STATE ---
# This is how Streamlit remembers the chat history across reruns (Multi-turn memory)
if "messages" not in st.session_state:
    st.session_state.messages = []

# Initialize the AI Agent only once to avoid reloading models every click
if "agent" not in st.session_state:
    with st.spinner("Initializing Local Vector DB & AI Engine..."):
        st.session_state.agent = AdaptiveAgent()

# --- DISPLAY CHAT HISTORY ---
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        
        # If it's an AI message, display the extra metadata badges
        if message["role"] == "assistant" and "metadata" in message:
            meta = message["metadata"]
            
            # Badge for Persona
            st.caption(f"🎯 **Detected Persona:** `{meta['persona']}`")
            
            # Show sources if it didn't escalate
            if not meta.get("escalated", False) and meta.get("context_used"):
                st.caption(f"📚 **Sources Used:** {', '.join(meta['context_used'])}")
                
            # Show Escalation JSON if it did escalate
            if meta.get("escalated", False):
                st.error("🚨 **Ticket Escalated to Human Support**")
                with st.expander("View Escalation JSON Handoff"):
                    st.code(meta.get("handoff_summary", "{}"), language="json")

# --- USER INPUT HANDLING ---
raw_prompt = st.chat_input("Describe your issue (e.g., 'I can't reset my password! Help!')")

if raw_prompt:
    # 1. Sanitize Input (Strip whitespace, prevent empty submissions)
    prompt = raw_prompt.strip()
    if not prompt:
        st.warning("Please enter a valid message.")
        st.stop()

    # 2. Add user message to UI and history
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # 3. Generate AI Response
    with st.chat_message("assistant"):
        with st.spinner("Analyzing request and retrieving context..."):
            try:
                # Call our backend orchestrator
                result = st.session_state.agent.generate_response(prompt)
                
                # Check if it was a Cache Hit (If we added a flag in generator.py, 
                # but since we didn't, we just display the standard response)
                st.markdown(result["response"])
                
                # Display the metadata badges
                st.caption(f"🎯 **Detected Persona:** `{result['persona']}`")
                
                if not result.get("escalated", False) and result.get("context_used"):
                    st.caption(f"📚 **Sources Used:** {', '.join(result['context_used'])}")
                    
                if result.get("escalated", False):
                    st.error("🚨 **Ticket Escalated to Human Support**")
                    with st.expander("View Escalation JSON Handoff"):
                        st.code(result.get("handoff_summary", "{}"), language="json")
                
                # Save AI response to history
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": result["response"],
                    "metadata": result
                })
                
            except Exception as e:
                st.error(f"An error occurred: {e}")