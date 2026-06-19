import os
import glob
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
import chromadb
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class LocalRAGPipeline:
    def __init__(self, db_dir="./chroma_db"):
        # 1. Initialize LOCAL HuggingFace Embeddings (No API Rate Limits!)
        # all-MiniLM-L6-v2 is fast, lightweight, and perfect for local CPUs.
        print("Loading local embedding model...")
        self.embeddings_model = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
        
        # 2. Initialize ChromaDB
        self.chroma_client = chromadb.PersistentClient(path=db_dir)
        self.collection = self.chroma_client.get_or_create_collection(name="saas_support_kb")
        
        # 3. Initialize Text Splitter
        self.splitter = RecursiveCharacterTextSplitter(chunk_size=400, chunk_overlap=40)

    def get_embedding(self, text: str) -> list:
        """Generate embeddings locally."""
        # HuggingFaceEmbeddings returns a list of floats
        return self.embeddings_model.embed_query(text)

    def parse_file(self, file_path: str) -> str:
        """Extract text based on file extension."""
        ext = os.path.splitext(file_path)[1].lower()
        if ext in ['.txt', '.md']:
            with open(file_path, "r", encoding="utf-8") as f:
                return f.read()
        elif ext == '.pdf':
            reader = PdfReader(file_path)
            return "\n".join([page.extract_text() for page in reader.pages if page.extract_text()])
        else:
            return ""

    def ingest_directory(self, data_dir: str):
        """Read all files, chunk them, and add to Vector DB locally."""
        print(f"\n--- Starting Local Ingestion from '{data_dir}' ---")
        
        files = []
        for ext in ('*.txt', '*.md', '*.pdf'):
            files.extend(glob.glob(os.path.join(data_dir, ext)))
        
        for file_path in files:
            doc_name = os.path.basename(file_path)
            print(f"Processing: {doc_name}")
            
            content = self.parse_file(file_path)
            if not content:
                continue

            chunks = self.splitter.split_text(content)

            for idx, chunk in enumerate(chunks):
                try:
                    embedding = self.get_embedding(chunk)
                    chunk_id = f"{doc_name}_chunk_{idx}"

                    self.collection.upsert( 
                        ids=[chunk_id],
                        embeddings=[embedding],
                        metadatas=[{"source": doc_name, "chunk_index": idx}],
                        documents=[chunk]
                    )
                except Exception as e:
                    print(f"Failed to embed chunk {idx} of {doc_name}: {e}")
                    
        print("--- Ingestion Complete! ---")

    def retrieve_context(self, query: str, top_k: int = 3) -> list:
        """Perform search based on cosine similarity scores."""
        query_vector = self.get_embedding(query)

        results = self.collection.query(
            query_embeddings=[query_vector],
            n_results=top_k
        )

        retrieved_items = []
        if results and results['documents'] and len(results['documents'][0]) > 0:
            for i in range(len(results['documents'][0])):
                distance = results['distances'][0][i] if results['distances'] else 0.0
                # Convert distance to a simulated confidence score (0 to 1)
                score = max(0.0, 1.0 - distance) 
                
                retrieved_items.append({
                    "text": results['documents'][0][i],
                    "source": results['metadatas'][0][i]['source'],
                    "score": score
                })
        return retrieved_items

# --- SPRINT 1 TEST RUNNER ---
if __name__ == "__main__":
    if not os.path.exists("data"):
        print("Error: 'data' folder not found.")
        exit()
        
    pipeline = LocalRAGPipeline()
    
    # 1. Run Ingestion (Should not hit any rate limits now!)
    pipeline.ingest_directory("data")
    
    # 2. Test Retrieval
    test_query = "How do I reset my password?"
    print(f"\nTesting Retrieval for query: '{test_query}'")
    results = pipeline.retrieve_context(test_query)
    
    for idx, res in enumerate(results):
        print(f"\n--- Result {idx+1} (Score: {res['score']:.2f}) ---")
        print(f"Source: {res['source']}")
        print(f"Text: {res['text'][:150]}...")