from transformers import AutoTokenizer, AutoModelForCausalLM, BitsAndBytesConfig
from sentence_transformers import SentenceTransformer
import torch
import os
from dotenv import load_dotenv

load_dotenv()
hf_token = os.getenv('HF_TOKEN')

print("🔧 Setting up Mistral 7B locally...")
print(f"💾 Models will be saved to: D:\\RAG\\models\\")

os.makedirs('D:/RAG/models', exist_ok=True)
os.makedirs('D:/RAG/embeddings', exist_ok=True)

# ============================================
# MISTRAL 7B INSTRUCT V0.3
# ============================================
print("\n📥 Downloading Mistral 7B Instruct v0.3...")
print("✅ No approval needed - download starts immediately!")

model_id = "mistralai/Mistral-7B-Instruct-v0.3"

quantization_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_compute_dtype=torch.float16,
    bnb_4bit_use_double_quant=True,
    bnb_4bit_quant_type="nf4"
)

print("  → Downloading tokenizer...")
tokenizer = AutoTokenizer.from_pretrained(
    model_id,
    token=hf_token,
    cache_dir='D:/RAG/models'
)

print("  → Downloading model (this will take 15-25 minutes)...")
print("  → Size: ~7-8GB")
model = AutoModelForCausalLM.from_pretrained(
    model_id,
    quantization_config=quantization_config,
    device_map="auto",
    token=hf_token,
    cache_dir='D:/RAG/models'
)

print("✅ Mistral 7B downloaded!")

# ============================================
# EMBEDDING MODEL
# ============================================
print("\n📥 Downloading Sentence Transformer...")
embedding_model = SentenceTransformer(
    'sentence-transformers/all-MiniLM-L6-v2',
    cache_folder='D:/RAG/embeddings'
)
print("✅ Embedding model downloaded!")

# ============================================
# TEST BOTH MODELS
# ============================================
print("\n🧪 Testing models on your RTX 5070Ti...")

# Test LLM
test_prompt = "[INST] What is machine learning in simple terms? [/INST]"
inputs = tokenizer(test_prompt, return_tensors="pt").to("cuda")

print("  → Generating test response...")
with torch.no_grad():
    outputs = model.generate(**inputs, max_new_tokens=100, do_sample=True, temperature=0.7)

response = tokenizer.decode(outputs[0], skip_special_tokens=True)
print(f"\n✅ LLM Test Response:\n{response}\n")

# Test Embeddings
test_embedding = embedding_model.encode("This is a test sentence for embeddings")
print(f"✅ Embedding Test: Shape {test_embedding.shape}, Dimensions: {len(test_embedding)}")

# Check GPU memory usage
print(f"\n💾 GPU Memory Allocated: {torch.cuda.memory_allocated(0) / 1024**3:.2f} GB")
print(f"💾 GPU Memory Reserved: {torch.cuda.memory_reserved(0) / 1024**3:.2f} GB")

print("\n🎉 All models downloaded and working perfectly!")
print(f"📍 Models saved to: D:\\RAG\\models\\")
print(f"📍 Embeddings saved to: D:\\RAG\\embeddings\\")
print(f"\n🚀 Ready to build your RAG system!")
