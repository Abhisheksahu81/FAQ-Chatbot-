"""FAQ Chatbot using semantic search (no API keys needed)."""
from typing import List, Dict, Any

from .vector_store import VectorStoreManager


class FAQChatbot:
    """FAQ Chatbot using semantic search with local embeddings."""

    def __init__(self, vector_store_manager: VectorStoreManager):
        """Initialize the chatbot.

        Args:
            vector_store_manager: Initialized VectorStoreManager
        """
        self.vector_store_manager = vector_store_manager

    def search_similar_faqs(self, question: str, k: int = 3) -> List[Dict[str, Any]]:
        """Search for similar FAQs using semantic search.

        Args:
            question: User's question
            k: Number of similar FAQs to return

        Returns:
            List of similar FAQs with scores
        """
        results = self.vector_store_manager.search_with_score(question, k=k)

        similar_faqs = [
            {
                "question": doc.metadata.get("question", ""),
                "answer": doc.metadata.get("answer", ""),
                "similarity_score": float(score)
            }
            for doc, score in results
        ]

        return similar_faqs

    def ask(self, question: str) -> Dict[str, Any]:
        """Ask a question and get the most relevant FAQ answer.

        This returns the top matching FAQ without AI generation.

        Args:
            question: User's question

        Returns:
            Dictionary containing the best match and all results
        """
        results = self.search_similar_faqs(question, k=3)

        if not results:
            return {
                "question": question,
                "answer": "I don't have any FAQs that match your question. Please try rephrasing or contact support.",
                "sources": []
            }

        # Return the best match
        best_match = results[0]

        return {
            "question": question,
            "answer": best_match["answer"],
            "sources": results
        }


def create_chatbot(
    faq_json_path: str = "data/sample_faqs.json",
    embedding_model: str = "all-MiniLM-L6-v2"
) -> FAQChatbot:
    """Create and initialize the FAQ chatbot.

    Args:
        faq_json_path: Path to FAQ JSON file
        embedding_model: HuggingFace model name for embeddings

    Returns:
        Initialized FAQChatbot
    """
    from .vector_store import initialize_vector_store

    # Initialize vector store with local embeddings
    vector_store_manager = initialize_vector_store(faq_json_path, embedding_model)

    # Create chatbot
    chatbot = FAQChatbot(vector_store_manager)

    return chatbot


if __name__ == "__main__":
    """Test the chatbot."""

    print("Initializing FAQ Chatbot...")
    chatbot = create_chatbot()

    print("\n" + "="*70)
    print("FAQ Chatbot Ready! (Using local embeddings)")
    print("="*70)

    # Test queries
    test_queries = [
        "What is semantic search?",
        "How much does it cost?",
        "Can I use my own data?",
        "Tell me about embeddings",
        "What is RAG?"
    ]

    for query in test_queries:
        print(f"\n🔍 Q: {query}")
        print("-" * 70)

        response = chatbot.ask(query)
        print(f"📝 A: {response['answer'][:200]}...")

        print(f"\n   Similar FAQs found: {len(response['sources'])}")
        for i, source in enumerate(response['sources'][:2], 1):
            similarity = max(0, (1 - source['similarity_score']/2) * 100)
            print(f"   {i}. [{similarity:.1f}%] {source['question']}")

        print()
