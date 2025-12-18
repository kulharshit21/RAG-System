import streamlit as st
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM, BitsAndBytesConfig
from sentence_transformers import SentenceTransformer
import chromadb
import os
from dotenv import load_dotenv

st.set_page_config(page_title="ResearchGPT", page_icon="🔬", layout="wide")

st.title("🔬 ResearchGPT - Academic Paper Q&A System")
st.markdown("**50,000 AI/ML Research Papers | 100% Local | Powered by RTX 5070Ti**")

# Initialize system (cached so it loads once)
@st.cache_resource
def load_rag_system():
    load_dotenv()
    hf_token = os.getenv('HF_TOKEN')
    
    # Load embedding model
    embedding_model = SentenceTransformer(
        'sentence-transformers/all-MiniLM-L6-v2',
        cache_folder='D:/RAG/embeddings'
    )
    
    # Load Mistral 7B
    quantization_config = BitsAndBytesConfig(
        load_in_4bit=True,
        bnb_4bit_compute_dtype=torch.float16,
        bnb_4bit_use_double_quant=True,
        bnb_4bit_quant_type="nf4"
    )
    
    model_id = "mistralai/Mistral-7B-Instruct-v0.3"
    
    tokenizer = AutoTokenizer.from_pretrained(
        model_id,
        token=hf_token,
        cache_dir='D:/RAG/models'
    )
    
    llm = AutoModelForCausalLM.from_pretrained(
        model_id,
        quantization_config=quantization_config,
        device_map="auto",
        token=hf_token,
        cache_dir='D:/RAG/models'
    )
    
    # Load vector DB
    client = chromadb.PersistentClient(path="D:/RAG/vector_db")
    collection = client.get_collection(name="research_papers")
    
    return embedding_model, tokenizer, llm, collection

# Load system
with st.spinner("🚀 Loading RAG system (first time takes 30 seconds)..."):
    embedding_model, tokenizer, llm, collection = load_rag_system()

st.success("✅ System Ready! | 💾 GPU: RTX 5070Ti | 📊 Papers: 50,000 | 🧮 Chunks: 91,802")

# Sidebar
with st.sidebar:
    st.markdown("### System Info")
    st.markdown(f"**Model:** Mistral 7B (4-bit)")
    st.markdown(f"**Papers:** 50,000")
    st.markdown(f"**Chunks:** 91,802")
    st.markdown(f"**GPU:** RTX 5070 Ti")
    st.markdown(f"**Memory:** {torch.cuda.memory_allocated(0) / 1024**3:.2f} GB")
    
    st.markdown("---")
    st.markdown("### Example Queries")
    examples = [
        "What are transformer architectures?",
        "Explain attention mechanisms",
        "What is transfer learning?",
        "How do GANs work?",
        "What are the latest advances in computer vision?"
    ]
    for ex in examples:
        if st.button(ex, key=ex):
            st.session_state.query = ex

# Main query interface
question = st.text_input(
    "🔍 Ask a question about AI/ML research:",
    value=st.session_state.get('query', ''),
    placeholder="E.g., What are attention mechanisms in neural networks?"
)

if st.button("🚀 Search & Answer", type="primary") and question:
    with st.spinner("🔍 Retrieving papers and generating answer..."):
        
        # 1. Retrieve documents
        query_embedding = embedding_model.encode(question).tolist()
        results = collection.query(
            query_embeddings=[query_embedding],
            n_results=5
        )
        
        # 2. Prepare context
        context = "\n\n".join(results['documents'][0])
        
        # 3. Create prompt
        prompt = f"""[INST] Based on the following research papers, answer the question accurately.

Context from papers:
{context}

Question: {question} [/INST]"""
        
        # 4. Generate answer
        inputs = tokenizer(prompt, return_tensors="pt", truncation=True, max_length=2048).to("cuda")
        
        with torch.no_grad():
            outputs = llm.generate(
                **inputs,
                max_new_tokens=300,
                temperature=0.7,
                do_sample=True,
                pad_token_id=tokenizer.eos_token_id
            )
        
        answer = tokenizer.decode(outputs[0], skip_special_tokens=True)
        
        if "[/INST]" in answer:
            answer = answer.split("[/INST]")[-1].strip()
        
        # Display answer
        st.markdown("---")
        st.markdown("### 📝 Answer:")
        st.write(answer)
        
        # Display sources
        st.markdown("---")
        st.markdown("### 📚 Source Papers:")
        for i, meta in enumerate(results['metadatas'][0]):
            with st.expander(f"📄 {i+1}. {meta['title']}"):
                st.markdown(f"**Paper ID:** {meta['paper_id']}")
                st.markdown(f"**Year:** {meta['year']}")
                st.markdown(f"**Categories:** {meta['categories']}")
                st.markdown(f"**Relevance:** Chunk {meta['chunk_index']+1}/{meta['total_chunks']}")

# Footer
st.markdown("---")
st.markdown("**Built with:** Mistral 7B + ChromaDB + Sentence-BERT | **Portfolio Project by:** Your Name")
