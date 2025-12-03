# FAQ Chatbot with Semantic Search

A **100% local** FAQ chatbot using semantic search with FAISS vector database and HuggingFace embeddings. **No API keys required!**

## Features

- ✅ **100% Free** - No API costs, runs completely locally
- ✅ **Semantic Search** - Understands question intent, not just keywords
- ✅ **FAISS Vector Database** - Fast similarity search
- ✅ **Local Embeddings** - HuggingFace models (no cloud dependencies)
- ✅ **FastAPI Backend** - Modern REST API with automatic documentation
- ✅ **Web UI** - Clean, responsive interface
- ✅ **15 Sample FAQs** - Pre-loaded with AI/ML/vector database questions

## Tech Stack

- **Vector Database**: FAISS (Facebook AI Similarity Search)
- **Embeddings**: HuggingFace Sentence Transformers (local)
- **Framework**: LangChain
- **Backend**: FastAPI
- **Package Manager**: uv

## Project Structure

```
Chatbot/
├── data/
│   ├── sample_faqs.json        # Sample FAQ data
│   └── faiss_index/            # FAISS vector store (generated)
├── src/faq_chatbot/
│   ├── vector_store.py         # FAISS vector database
│   ├── chatbot.py              # Semantic search chatbot
│   └── main.py                 # FastAPI application
├── static/
│   └── index.html              # Web interface
├── pyproject.toml              # Dependencies
└── README.md
```

## Quick Start

### 1. Build Vector Store

```bash
uv run python -m src.faq_chatbot.vector_store
```

This will:
- Download embedding model (~80MB, first run only)
- Load FAQs from `data/sample_faqs.json`
- Create FAISS index at `data/faiss_index/`
- Run test searches

### 2. Test the Chatbot

```bash
uv run python -m src.faq_chatbot.chatbot
```

### 3. Start API Server

```bash
uv run uvicorn src.faq_chatbot.main:app --reload
```

Server runs at:
- API: `http://localhost:8000`
- Docs: `http://localhost:8000/docs`
- Web UI: `http://localhost:8000/static/index.html`

## Usage

### Web Interface

Open `http://localhost:8000/static/index.html` and start asking questions!

### API Examples

```bash
# Ask a question
curl -X POST "http://localhost:8000/ask" \
  -H "Content-Type: application/json" \
  -d '{"question": "What is semantic search?"}'

# Search similar FAQs
curl -X POST "http://localhost:8000/search" \
  -H "Content-Type: application/json" \
  -d '{"question": "vector database", "k": 3}'

# Get FAQ count
curl "http://localhost:8000/faqs/count"
```

### Python Code

```python
from src.faq_chatbot.chatbot import create_chatbot

chatbot = create_chatbot()
response = chatbot.ask("What is RAG?")
print(response["answer"])
```

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Health check |
| `/health` | GET | Detailed health status |
| `/ask` | POST | Ask a question, get best matching FAQ |
| `/search` | POST | Search for similar FAQs with scores |
| `/faqs/count` | GET | Get total number of FAQs |

## How It Works

### Semantic Search Flow

```
User Question → Embedding Model → Vector → FAISS Search → Top K Similar FAQs → Best Match
```

1. **Question** is converted to a 384-dimensional vector using local embedding model
2. **FAISS** finds the most similar FAQ vectors (using cosine similarity)
3. **Best match** FAQ is returned as the answer

### Why Local Embeddings?

- ✅ **Free** - No API costs
- ✅ **Fast** - Embeddings generated locally (<50ms)
- ✅ **Private** - Your data stays on your machine
- ✅ **Offline** - Works without internet (after initial model download)

## Customization

### Use Your Own FAQs

1. **Create FAQ file** (`data/my_faqs.json`):

```json
[
  {
    "question": "Your question?",
    "answer": "Your answer."
  }
]
```

2. **Rebuild vector store**:

```bash
# Edit vector_store.py to point to your file, or:
uv run python -m src.faq_chatbot.vector_store
```

### Change Embedding Model

Edit `src/faq_chatbot/vector_store.py:177`:

```python
manager = initialize_vector_store(
    faq_path,
    model_name="all-mpnet-base-v2"  # Better quality, 768 dims, 420MB
    # or "multi-qa-MiniLM-L6-cos-v1"  # Optimized for Q&A
)
```

**Available Models:**
- `all-MiniLM-L6-v2` (default) - Fast, 384 dims, 80MB
- `all-mpnet-base-v2` - Better quality, 768 dims, 420MB
- `multi-qa-MiniLM-L6-cos-v1` - Q&A optimized, 384 dims, 80MB

## Performance

- **Vector Store Creation**: ~5-10 seconds for 15 FAQs
- **Embedding Generation**: <50ms per query
- **FAISS Search**: <10ms
- **Total Query Time**: <100ms

## Development

```bash
# Reinstall dependencies
uv sync

# Run tests
uv run python -m src.faq_chatbot.vector_store  # Test vector store
uv run python -m src.faq_chatbot.chatbot       # Test chatbot

# Start server with auto-reload
uv run uvicorn src.faq_chatbot.main:app --reload
```

## Deployment

For production:

1. **Containerize** with Docker
2. **Use cloud vector DB** (Pinecone/Qdrant) for persistence
3. **Add authentication** to API endpoints
4. **Enable rate limiting**
5. **Add monitoring** (logging, metrics)

### Docker Example

```dockerfile
FROM python:3.13-slim
WORKDIR /app
COPY . .
RUN pip install uv && uv sync
CMD ["uv", "run", "uvicorn", "src.faq_chatbot.main:app", "--host", "0.0.0.0"]
```

## Learning Path

This project teaches:

1. **Vector Embeddings** - Converting text to numbers
2. **Semantic Search** - Understanding meaning, not keywords
3. **FAISS** - Fast similarity search
4. **LangChain** - Building retrieval applications
5. **FastAPI** - Modern Python web APIs

## Troubleshooting

### "Vector store not found"
```bash
uv run python -m src.faq_chatbot.vector_store
```

### "Module not found"
```bash
uv sync
```

### Port already in use
```bash
uv run uvicorn src.faq_chatbot.main:app --port 8001
```

## Next Steps

- ✅ Add more FAQs to `data/sample_faqs.json`
- ✅ Try different embedding models
- ✅ Deploy to production
- ✅ Add conversation memory
- ✅ Implement feedback collection
- ✅ Add analytics and monitoring

## Resources

- [FAISS Documentation](https://faiss.ai/)
- [Sentence Transformers](https://www.sbert.net/)
- [LangChain](https://python.langchain.com/)
- [FastAPI](https://fastapi.tiangolo.com/)

## License

MIT License - Free to use for learning and commercial projects!

---

**100% Local. 100% Free. 100% Working.** 🚀
