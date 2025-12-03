# Quick Start Guide

## Prerequisites

- Python 3.13+
- uv package manager
- **No API keys needed!** 🎉

## Step 1: Build Vector Database

```bash
uv run python -m src.faq_chatbot.vector_store
```

Expected output:
```
Building FAISS Vector Store with LOCAL Embeddings
(No OpenAI API key needed!)
Loading local embedding model: all-MiniLM-L6-v2
(First run will download the model - may take a minute)
✓ Embedding model loaded successfully!
Loaded 15 FAQs from data/sample_faqs.json
Creating embeddings locally (this may take a moment)...
✓ Vector store created and saved to data/faiss_index
```

**First run**: Downloads ~80MB embedding model (one-time only)
**Subsequent runs**: Loads model from cache (~2 seconds)

## Step 2: Test the Chatbot

```bash
uv run python -m src.faq_chatbot.chatbot
```

You'll see:
- 5 test questions
- Semantic search results
- Similarity scores
- Best matching FAQs

## Step 3: Start API Server

```bash
uv run uvicorn src.faq_chatbot.main:app --reload
```

Server will start at: **http://localhost:8000**

## Step 4: Use the Chatbot

### Option 1: Web UI (Easiest)

Open in browser: **http://localhost:8000/static/index.html**

### Option 2: API Documentation

Open in browser: **http://localhost:8000/docs**

Interactive Swagger UI to test all endpoints

### Option 3: Command Line

```bash
# Ask a question
curl -X POST "http://localhost:8000/ask" \
  -H "Content-Type: application/json" \
  -d '{"question": "What is semantic search?"}'

# Search for similar FAQs
curl -X POST "http://localhost:8000/search" \
  -H "Content-Type: application/json" \
  -d '{"question": "vector database", "k": 3}'
```

### Option 4: Python Script

```python
from src.faq_chatbot.chatbot import create_chatbot

# Create chatbot
chatbot = create_chatbot()

# Ask questions
response = chatbot.ask("What is RAG?")
print(f"Answer: {response['answer']}")

# Search FAQs
results = chatbot.search_similar_faqs("embeddings", k=3)
for i, result in enumerate(results, 1):
    print(f"{i}. {result['question']}")
```

## Common Commands

```bash
# Reinstall dependencies
uv sync

# Build vector store
uv run python -m src.faq_chatbot.vector_store

# Test chatbot
uv run python -m src.faq_chatbot.chatbot

# Start server (with auto-reload)
uv run uvicorn src.faq_chatbot.main:app --reload

# Start server (different port)
uv run uvicorn src.faq_chatbot.main:app --port 8001
```

## Troubleshooting

### "Vector store not found"
```bash
# Build it first
uv run python -m src.faq_chatbot.vector_store
```

### "Module not found"
```bash
# Reinstall dependencies
uv sync
```

### Port already in use
```bash
# Use a different port
uv run uvicorn src.faq_chatbot.main:app --port 8001
```

### Slow first run
First run downloads the embedding model (~80MB). Subsequent runs are fast!

## What's Happening Behind the Scenes?

### When you build the vector store:
1. HuggingFace model is downloaded (first time only)
2. 15 FAQs are loaded from JSON
3. Each FAQ is converted to a 384-dimensional vector
4. Vectors are stored in FAISS index (`data/faiss_index/`)

### When you ask a question:
1. Your question is converted to a 384-dimensional vector (locally)
2. FAISS finds the most similar FAQ vectors (< 10ms)
3. Best matching FAQ is returned as the answer

### No API calls. No costs. All local! 🚀

## Next Steps

1. ✅ Try different questions in the web UI
2. ✅ Check out the API documentation at `/docs`
3. ✅ Modify `data/sample_faqs.json` with your own FAQs
4. ✅ Rebuild the vector store
5. ✅ Read the full README.md for customization

## File Structure

```
.
├── data/
│   ├── sample_faqs.json        # Your FAQs (edit this!)
│   └── faiss_index/            # Auto-generated index
├── src/faq_chatbot/
│   ├── vector_store.py         # Vector DB management
│   ├── chatbot.py              # Semantic search logic
│   └── main.py                 # FastAPI app
├── static/
│   └── index.html              # Web interface
└── README.md                   # Full documentation
```

## Performance

- First run: ~30 seconds (model download)
- Subsequent runs: ~2 seconds (load from cache)
- Query time: <100ms
- 100% free, 100% local!

Happy chatting! 🎉
