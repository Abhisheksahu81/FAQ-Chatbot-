"""FastAPI application for FAQ Chatbot (no API keys needed)."""
from typing import List, Dict, Any

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from .chatbot import create_chatbot, FAQChatbot

# Initialize FastAPI app
app = FastAPI(
    title="FAQ Chatbot API",
    description="Semantic search FAQ chatbot using FAISS and local embeddings",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Global chatbot instance
chatbot: FAQChatbot = None


# Pydantic models
class QuestionRequest(BaseModel):
    """Request model for asking a question."""
    question: str = Field(..., min_length=1, description="The question to ask")
    k: int = Field(default=3, ge=1, le=10, description="Number of similar FAQs to retrieve")


class SimilarFAQ(BaseModel):
    """Similar FAQ model."""
    question: str
    answer: str
    similarity_score: float


class ChatResponse(BaseModel):
    """Response model for chat."""
    question: str
    answer: str
    sources: List[SimilarFAQ]


class SearchResponse(BaseModel):
    """Response model for FAQ search."""
    query: str
    results: List[SimilarFAQ]


class HealthResponse(BaseModel):
    """Health check response."""
    status: str
    message: str


@app.on_event("startup")
async def startup_event():
    """Initialize chatbot on startup."""
    global chatbot

    print("Initializing FAQ Chatbot with local embeddings...")
    chatbot = create_chatbot(faq_json_path="data/sample_faqs.json")
    print("FAQ Chatbot initialized successfully!")


@app.get("/", response_model=HealthResponse)
async def root():
    """Root endpoint - health check."""
    return {
        "status": "ok",
        "message": "FAQ Chatbot API is running. Visit /docs for API documentation."
    }


@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint."""
    if chatbot is None:
        raise HTTPException(status_code=503, detail="Chatbot not initialized")

    return {
        "status": "healthy",
        "message": "FAQ Chatbot is ready to answer questions"
    }


@app.post("/ask", response_model=ChatResponse)
async def ask_question(request: QuestionRequest):
    """Ask a question to the FAQ chatbot.

    Returns the most relevant FAQ answer using semantic search.

    Args:
        request: Question request containing the user's question

    Returns:
        Chat response with answer and source documents
    """
    if chatbot is None:
        raise HTTPException(status_code=503, detail="Chatbot not initialized")

    try:
        response = chatbot.ask(request.question)
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing question: {str(e)}")


@app.post("/search", response_model=SearchResponse)
async def search_faqs(request: QuestionRequest):
    """Search for similar FAQs using semantic search.

    Args:
        request: Search request containing the query

    Returns:
        List of similar FAQs with similarity scores
    """
    if chatbot is None:
        raise HTTPException(status_code=503, detail="Chatbot not initialized")

    try:
        results = chatbot.search_similar_faqs(request.question, k=request.k)
        return {
            "query": request.question,
            "results": results
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error searching FAQs: {str(e)}")


@app.get("/faqs/count")
async def get_faq_count():
    """Get the total number of FAQs in the vector store."""
    if chatbot is None:
        raise HTTPException(status_code=503, detail="Chatbot not initialized")

    try:
        total_docs = chatbot.vector_store_manager.vector_store.index.ntotal
        return {
            "total_faqs": total_docs,
            "message": f"Vector store contains {total_docs} FAQ documents"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting FAQ count: {str(e)}")


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "faq_chatbot.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
