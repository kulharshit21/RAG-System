import chromadb
from sentence_transformers import SentenceTransformer
import json
from tqdm import tqdm
import os

print("🚀 Creating Vector Database...")

# Load embedding model
print("📥 Loading embedding model from cache...")
embedding_model = SentenceTransformer(
    'sentence-transformers/all-MiniLM-L6-v2',
    cache_folder='D:/RAG/embeddings'
)

# Initialize ChromaDB
print("🗄️ Initializing ChromaDB...")
client = chromadb.PersistentClient(path="D:/RAG/vector_db")

# Delete old collection if exists
try:
    client.delete_collection(name="research_papers")
except:
    pass

# Create new collection
collection = client.create_collection(
    name="research_papers",
    metadata={"description": "arXiv research papers"}
)

# Load processed papers
print("📂 Loading processed papers...")
with open('D:/RAG/processed_data.json', 'r', encoding='utf-8') as f:
    papers = json.load(f)

print(f"📊 Found {len(papers)} papers to index")

# Chunk text function
def chunk_text(text, chunk_size=1000, overlap=200):
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap
    return chunks

# Process papers
print("🔧 Creating embeddings and indexing...")

batch_size = 100
all_chunks = []
all_metadatas = []
all_ids = []
chunk_id = 0

for paper in tqdm(papers):
    # Get text to chunk
    if 'abstract' in paper:
        text = f"{paper.get('title', '')} {paper.get('abstract', '')}"
    else:
        text = paper.get('text', '')
    
    chunks = chunk_text(text)
    
    for i, chunk in enumerate(chunks):
        if len(chunk.strip()) < 50:  # Skip tiny chunks
            continue
            
        all_chunks.append(chunk)
        all_metadatas.append({
            'title': paper.get('title', paper.get('filename', 'Unknown')),
            'chunk_index': i
        })
        all_ids.append(f"doc_{chunk_id}")
        chunk_id += 1
        
        # Add in batches
        if len(all_chunks) >= batch_size:
            embeddings = embedding_model.encode(all_chunks, show_progress_bar=False).tolist()
            collection.add(
                embeddings=embeddings,
                documents=all_chunks,
                metadatas=all_metadatas,
                ids=all_ids
            )
            all_chunks = []
            all_metadatas = []
            all_ids = []

# Add remaining
if all_chunks:
    embeddings = embedding_model.encode(all_chunks, show_progress_bar=False).tolist()
    collection.add(
        embeddings=embeddings,
        documents=all_chunks,
        metadatas=all_metadatas,
        ids=all_ids
    )

print(f"\n✅ Vector database created!")
print(f"📊 Total chunks indexed: {chunk_id}")
print(f"📍 Database saved to: D:\\RAG\\vector_db\\")

