# 📘 PDF Embedding Pipeline with Pinecone and Llama Embeddings

This project builds a **semantic embedding index** from PDF files using the **Llama 2 text embedding model** and stores them in **Pinecone**, a vector database.  
It automates text extraction, chunking, embedding, and upserting — enabling efficient **semantic search** or **question answering** over your documents.

---

## 🚀 Features

- 🧩 Extracts and preprocesses text from multiple PDFs  
- ✂️ Splits text into chunks for embedding  
- 🦙 Uses `llama-text-embed-v2` to generate embeddings  
- 🌲 Stores embeddings efficiently in **Pinecone**  
- 📂 Organized by `namespace` for easy querying  
- ✅ Modular, extensible, and ready for integration into RAG pipelines

---

## 🗂️ Project Structure

project-root/
│
├── pdf_texts.json           # Extracted text data (filename + text)
├── main.py                  # Main script for embedding & upserting
├── .env                     # Contains Pinecone API keys and settings
├── requirements.txt         # Python dependencies
└── README.md                # Project documentation


---

## ⚙️ Setup

### 1. Clone the Repository

```bash
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>
```

### 2. Create and Activate a Virtual Environment

python -m venv venv
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows

### 3. Install Dependencies

pip install -r requirements.txt

🔑 Environment Variables

Create a .env file in your project root with the following keys:

PINECONE_API_KEY=your-pinecone-api-key
PINECONE_ENV=us-east-1

You can obtain the API key from Pinecone.


🧰 How It Works

Step 1: Load Pinecone

The script initializes the Pinecone client and checks if an index exists; if not, it creates one using the Llama embedding model.

Step 2: Chunk PDFs

Each PDF text is split into chunks of configurable size (default: 1000 characters) for better embedding and retrieval performance.

Step 3: Upsert Records

Each chunk is embedded and stored in Pinecone with metadata fields like source (filename) and chunk_text.

