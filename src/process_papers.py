import os
import json
import pymupdf
from tqdm import tqdm

dataset_path = "D:/RAG/Dataset"
output_path = "D:/RAG/processed_data.json"

print(f"📂 Checking dataset: {dataset_path}")

# Check dataset
if not os.path.exists(dataset_path):
    print("❌ Dataset folder not found!")
    exit()

files = os.listdir(dataset_path)
print(f"📊 Found {len(files)} files")

# Check file types
json_files = [f for f in files if f.endswith('.json')]
pdf_files = [f for f in files if f.endswith('.pdf')]

print(f"📄 JSON files: {len(json_files)}")
print(f"📄 PDF files: {len(pdf_files)}")

# Function to extract text from PDF
def extract_text_from_pdf(pdf_path):
    try:
        doc = pymupdf.open(pdf_path)
        text = ""
        for page in doc:
            text += page.get_text()
        doc.close()
        return text
    except Exception as e:
        return None

papers = []

# Process based on what you have
if json_files:
    print(f"\n📥 Processing JSON metadata...")
    # If you have arxiv-metadata-oai-snapshot.json
    with open(os.path.join(dataset_path, json_files[0]), 'r') as f:
        for line in tqdm(f):
            try:
                paper = json.loads(line)
                papers.append({
                    'id': paper.get('id', ''),
                    'title': paper.get('title', ''),
                    'abstract': paper.get('abstract', ''),
                    'authors': paper.get('authors', ''),
                    'categories': paper.get('categories', '')
                })
                if len(papers) >= 10000:  # Limit to first 10k for testing
                    break
            except:
                continue

elif pdf_files:
    print(f"\n📥 Processing PDF files...")
    for pdf_file in tqdm(pdf_files[:1000]):  # First 1000 PDFs
        pdf_path = os.path.join(dataset_path, pdf_file)
        text = extract_text_from_pdf(pdf_path)
        if text:
            papers.append({
                'filename': pdf_file,
                'text': text[:5000],  # First 5000 chars
                'length': len(text)
            })

print(f"\n✅ Processed {len(papers)} papers")
print(f"💾 Saving to: {output_path}")

with open(output_path, 'w', encoding='utf-8') as f:
    json.dump(papers, f, indent=2)

print("✅ Processing complete!")
print(f"📊 Sample paper: {papers[0].get('title', papers[0].get('filename', 'Unknown'))}")

