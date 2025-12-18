import torch
from transformers import AutoTokenizer, AutoModelForCausalLM, BitsAndBytesConfig
from sentence_transformers import SentenceTransformer
import chromadb
import os
from dotenv import load_dotenv

class LocalRAGSystem:
    def __init__(self):
        print("🚀 Initializing Local RAG System with Mistral 7B...")
        
        load_dotenv()
        hf_token = os.getenv('HF_TOKEN')
        
        # Load Mistral 7B
        print("📥 Loading Mistral 7B from cache...")
        quantization_config = BitsAndBytesConfig(
            load_in_4bit=True,
            bnb_4bit_compute_dtype=torch.float16,
            bnb_4bit_use_double_quant=True,
            bnb_4bit_quant_type="nf4"
        )
        
        model_id = "mistralai/Mistral-7B-Instruct-v0.3"
        
        self.tokenizer = AutoTokenizer.from_pretrained(
            model_id,
            token=hf_token,
            cache_dir='D:/RAG/models'
        )
        
        self.llm = AutoModelForCausalLM.from_pretrained(
            model_id,
            quantization_config=quantization_config,
            device_map="auto",
            token=hf_token,
            cache_dir='D:/RAG/models'
        )
        
        print("📥 Loading embedding model from cache...")
        self.embedding_model = SentenceTransformer(
            'sentence-transformers/all-MiniLM-L6-v2',
            cache_folder='D:/RAG/embeddings'
        )
        
        print("🗄️ Loading vector database...")
        self.client = chromadb.PersistentClient(path="D:/RAG/vector_db")
        self.collection = self.client.get_collection(name="research_papers")
        
        print("✅ RAG System Ready!")
    
    def query(self, question, top_k=5):
        print(f"\n🔍 Query: {question}")
        
        # Retrieve relevant documents
        print("📚 Retrieving relevant documents...")
        query_embedding = self.embedding_model.encode(question).tolist()
        
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k
        )
        
        context = "\n\n".join(results['documents'][0])
        
        # Mistral-specific prompt format
        prompt = f"""[INST] Based on the following research papers, answer the question accurately. Provide specific details and cite relevant information from the papers.

Context from papers:
{context}

Question: {question} [/INST]"""
        
        print("🤖 Generating answer with Mistral 7B...")
        inputs = self.tokenizer(prompt, return_tensors="pt", truncation=True, max_length=2048).to("cuda")
        
        with torch.no_grad():
            outputs = self.llm.generate(
                **inputs,
                max_new_tokens=300,
                temperature=0.7,
                top_p=0.9,
                do_sample=True,
                pad_token_id=self.tokenizer.eos_token_id
            )
        
        answer = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
        
        # Extract only the answer part (after [/INST])
        if "[/INST]" in answer:
            answer = answer.split("[/INST]")[-1].strip()
        
        return {
            'answer': answer,
            'sources': results['metadatas'][0],
            'num_sources': len(results['documents'][0])
        }

if __name__ == "__main__":
    rag = LocalRAGSystem()
    result = rag.query("What are transformer models in deep learning?")
    
    print("\n" + "="*60)
    print("📝 ANSWER:")
    print("="*60)
    print(result['answer'])
    print("\n" + "="*60)
    print(f"📚 Sources used: {result['num_sources']} documents")
    print("="*60)
