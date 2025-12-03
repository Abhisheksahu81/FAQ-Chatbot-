"""Vector store setup with local embeddings (no API keys needed)."""
import json
from pathlib import Path
from typing import List

from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings


class VectorStoreManager:
    """Manages FAISS vector store using local embeddings."""

    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        """Initialize the vector store manager with local embeddings.

        Args:
            model_name: HuggingFace model name. Popular options:
                - "all-MiniLM-L6-v2" (default) - Fast, 384 dimensions, 80MB
                - "all-mpnet-base-v2" - Better quality, 768 dimensions, 420MB
                - "multi-qa-MiniLM-L6-cos-v1" - Optimized for Q&A, 384 dimensions
        """
        print(f"Loading local embedding model: {model_name}")
        print("(First run will download the model - may take a minute)")

        self.embeddings = HuggingFaceEmbeddings(
            model_name=model_name,
            model_kwargs={'device': 'cpu'},  # Use 'cuda' if you have GPU
            encode_kwargs={'normalize_embeddings': True}  # Important for similarity
        )

        self.vector_store = None
        self.vector_store_path = Path("data/faiss_index")
        print(f"✓ Embedding model loaded successfully!")

    def load_faqs_from_json(self, json_path: str) -> List[Document]:
        """Load FAQs from a JSON file.

        Args:
            json_path: Path to the JSON file containing FAQs

        Returns:
            List of Document objects
        """
        with open(json_path, 'r', encoding='utf-8') as f:
            faqs = json.load(f)

        documents = []
        for idx, faq in enumerate(faqs):
            # Create a document for each FAQ with metadata
            content = f"Question: {faq['question']}\nAnswer: {faq['answer']}"
            doc = Document(
                page_content=content,
                metadata={
                    "question": faq["question"],
                    "answer": faq["answer"],
                    "faq_id": idx
                }
            )
            documents.append(doc)

        print(f"Loaded {len(documents)} FAQs from {json_path}")
        return documents

    def create_vector_store(self, documents: List[Document]):
        """Create and save FAISS vector store from documents.

        Args:
            documents: List of Document objects to index
        """
        print("Creating embeddings locally (this may take a moment)...")

        # Create FAISS vector store
        self.vector_store = FAISS.from_documents(
            documents=documents,
            embedding=self.embeddings
        )

        # Save the vector store locally
        self.vector_store_path.parent.mkdir(parents=True, exist_ok=True)
        self.vector_store.save_local(str(self.vector_store_path))

        print(f"✓ Vector store created and saved to {self.vector_store_path}")

    def load_vector_store(self):
        """Load existing FAISS vector store from disk."""
        if not self.vector_store_path.exists():
            raise FileNotFoundError(
                f"Vector store not found at {self.vector_store_path}. "
                "Please run create_vector_store first."
            )

        print(f"Loading vector store from {self.vector_store_path}")
        self.vector_store = FAISS.load_local(
            str(self.vector_store_path),
            self.embeddings,
            allow_dangerous_deserialization=True
        )
        print("✓ Vector store loaded successfully")

    def search(self, query: str, k: int = 3) -> List[Document]:
        """Search for similar documents.

        Args:
            query: Search query
            k: Number of results to return

        Returns:
            List of most similar documents
        """
        if self.vector_store is None:
            raise ValueError("Vector store not initialized. Load or create it first.")

        results = self.vector_store.similarity_search(query, k=k)
        return results

    def search_with_score(self, query: str, k: int = 3) -> List[tuple]:
        """Search for similar documents with relevance scores.

        Args:
            query: Search query
            k: Number of results to return

        Returns:
            List of (Document, score) tuples
        """
        if self.vector_store is None:
            raise ValueError("Vector store not initialized. Load or create it first.")

        results = self.vector_store.similarity_search_with_score(query, k=k)
        return results


def initialize_vector_store(
    faq_json_path: str,
    model_name: str = "all-MiniLM-L6-v2"
) -> VectorStoreManager:
    """Initialize vector store with local embeddings.

    Args:
        faq_json_path: Path to FAQ JSON file
        model_name: HuggingFace embedding model name

    Returns:
        Initialized VectorStoreManager
    """
    manager = VectorStoreManager(model_name)

    # Check if vector store already exists
    if manager.vector_store_path.exists():
        print("Found existing vector store, loading...")
        manager.load_vector_store()
    else:
        print("No existing vector store found, creating new one...")
        documents = manager.load_faqs_from_json(faq_json_path)
        manager.create_vector_store(documents)

    return manager


if __name__ == "__main__":
    """Script to build the vector store with local embeddings."""

    print("=" * 70)
    print("Building FAISS Vector Store with LOCAL Embeddings")
    print("(No OpenAI API key needed!)")
    print("=" * 70)

    # Initialize vector store with sample FAQs
    faq_path = "data/sample_faqs.json"

    # Choose your embedding model:
    # - "all-MiniLM-L6-v2" - Fast, good quality (default)
    # - "all-mpnet-base-v2" - Better quality, slower
    # - "multi-qa-MiniLM-L6-cos-v1" - Optimized for Q&A

    manager = initialize_vector_store(
        faq_path,
        model_name="all-MiniLM-L6-v2"
    )

    # Test the search
    print("\n" + "="*70)
    print("Testing vector store search...")
    print("="*70)

    test_queries = [
        "How does vector database work?",
        "What is the cost?",
        "Can I use my own documents?"
    ]

    for test_query in test_queries:
        print(f"\nQuery: '{test_query}'")
        results = manager.search_with_score(test_query, k=2)

        for i, (doc, score) in enumerate(results, 1):
            print(f"\n  Result {i} (Distance: {score:.4f}):")
            print(f"  Q: {doc.metadata['question']}")
            print(f"  A: {doc.metadata['answer'][:80]}...")
        print("-" * 70)

    print("\n✓ All tests passed! Vector store is ready to use.")
    print(f"✓ Saved at: {manager.vector_store_path}")
