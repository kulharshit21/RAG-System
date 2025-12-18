# 🔬 ResearchGPT - Local RAG System for Academic Papers

A fully local Retrieval-Augmented Generation (RAG) system that answers questions about AI/ML research papers using **Mistral 7B** and **ChromaDB**. No API calls, 100% private and local.

## 🌟 Features

- **50,000+ AI/ML Research Papers** indexed from arXiv
- **Mistral 7B Instruct v0.3** (4-bit quantized) for answer generation
- **ChromaDB** vector database for semantic search
- **Sentence-BERT** embeddings for document retrieval
- **Streamlit** web interface for easy interaction
- **100% Local** - No external API calls, complete privacy

## 🖥️ System Requirements

- **GPU**: NVIDIA GPU with 8GB+ VRAM (tested on RTX 5070Ti 12GB)
- **RAM**: 16GB+ recommended
- **Storage**: ~20GB for models and vector database
- **Python**: 3.10+

## 📦 Installation

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd RAG
```

### 2. Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate  # Windows
# or
source venv/bin/activate  # Linux/Mac
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Hugging Face Token

Create a `.env` file in the root directory:

```env
HF_TOKEN=your_huggingface_token_here
```

Get your token from: https://huggingface.co/settings/tokens

### 5. Download Dataset

Download the arXiv metadata snapshot:
- Visit: https://www.kaggle.com/datasets/Cornell-University/arxiv
- Extract `arxiv-metadata-oai-snapshot.json` to `Dataset/` folder

## 🚀 Quick Start

### Step 1: Download Models

**⚠️ IMPORTANT: Models are NOT included in this repository due to size (~8GB).**

You need to download them locally:

```bash
python src/download_models.py
```

This will download:
- **Mistral 7B Instruct v0.3** (~7-8GB, 15-25 minutes) → Saved to `models/`
- **Sentence-BERT embedding model** (~90MB) → Saved to `embeddings/`

**Note:** Models are automatically cached in `models/` and `embeddings/` folders after first download. These folders are gitignored and won't be pushed to GitHub.

### Step 2: Process Papers

```bash
python src/process_papers.py
```

Processes papers from the dataset and saves to `processed_data.json`.

### Step 3: Create Vector Database

```bash
python src/create_vector_db.py
```

Creates embeddings and builds the ChromaDB vector database.

### Step 4: Launch Web Interface

```bash
streamlit run src/app.py
```

Open your browser to `http://localhost:8501` and start asking questions!

## 📓 Using the Jupyter Notebook

For a step-by-step interactive workflow, use `build_rag_system.ipynb`:

1. Open the notebook in Jupyter Lab/Notebook
2. Run cells sequentially
3. Adjust `SAMPLE_SIZE` in Cell 2 to process more/fewer papers
4. Monitor progress with built-in progress bars

## 📁 Project Structure

```
RAG/
├── src/
│   ├── download_models.py      # Download Mistral 7B and embeddings
│   ├── process_papers.py       # Process arXiv JSON dataset
│   ├── create_vector_db.py     # Build ChromaDB vector database
│   ├── rag_system.py           # RAG system class
│   └── app.py                  # Streamlit web interface
├── Dataset/                    # arXiv dataset (not included)
├── models/                      # Downloaded LLM models (gitignored)
├── embeddings/                 # Embedding models (gitignored)
├── vector_db/                  # ChromaDB storage (gitignored)
├── outputs/                    # Output files
├── build_rag_system.ipynb      # Interactive notebook
├── requirements.txt            # Python dependencies
├── .env                        # API keys (gitignored)
└── README.md                   # This file
```

## 🔧 Configuration

### Adjust Paper Processing

Edit `src/process_papers.py`:
- Change `SAMPLE_SIZE` to process more/fewer papers
- Modify `TARGET_CATEGORIES` to filter different paper categories

### Adjust RAG Parameters

Edit `src/rag_system.py`:
- `top_k`: Number of documents to retrieve (default: 5)
- `max_new_tokens`: Maximum response length (default: 300)
- `temperature`: Generation temperature (default: 0.7)

## 🎯 Example Queries

- "What are transformer architectures in deep learning?"
- "Explain attention mechanisms in neural networks"
- "What is transfer learning and how does it work?"
- "How do Generative Adversarial Networks (GANs) work?"
- "What are the latest advances in computer vision?"

## 🛠️ Technologies Used

- **PyTorch** - Deep learning framework
- **Transformers** - Hugging Face transformers library
- **BitsAndBytes** - 4-bit quantization
- **ChromaDB** - Vector database
- **Sentence-Transformers** - Embedding models
- **Streamlit** - Web interface
- **PyMuPDF** - PDF processing (if needed)

## 📊 Performance

- **Model Size**: ~7-8GB (4-bit quantized)
- **GPU Memory**: ~4-5GB VRAM usage
- **Processing Speed**: ~300-500 papers/minute
- **Query Time**: ~2-5 seconds per question

## 🔒 Privacy & Security

- **100% Local**: All processing happens on your machine
- **No API Calls**: No data sent to external services
- **API Keys**: Stored in `.env` (gitignored)
- **Models**: Downloaded locally, cached for reuse

## 🐛 Troubleshooting

### GPU Out of Memory

- Reduce batch size in `create_vector_db.py`
- Process fewer papers
- Use CPU mode (slower but works)

### Model Download Fails

- Check your Hugging Face token in `.env`
- Ensure stable internet connection
- Models are large (~7GB), download may take time

### Vector DB Not Found

- Run `create_vector_db.py` first
- Check that `processed_data.json` exists
- Verify ChromaDB path in code

## 📝 License

This project is for educational and research purposes.

## 🙏 Acknowledgments

- **Mistral AI** for the Mistral 7B model
- **ChromaDB** for the vector database
- **arXiv** for the research paper dataset
- **Hugging Face** for model hosting and transformers library

## 📧 Contact

For questions or issues, please open an issue on GitHub.

---

**Built with ❤️ using Mistral 7B, ChromaDB, and Streamlit**

