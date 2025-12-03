"""Quick test script to verify setup is complete."""
import os
import sys
from pathlib import Path

def check_setup():
    """Check if all required files and setup are complete."""
    print("=" * 60)
    print("FAQ Chatbot - Setup Verification")
    print("=" * 60)

    errors = []
    warnings = []

    # Check 1: .env file
    print("\n[1/6] Checking environment file...")
    if Path(".env").exists():
        with open(".env", "r") as f:
            content = f.read()
            if "OPENAI_API_KEY" in content and "sk-" in content:
                print("✓ .env file exists with API key")
            else:
                errors.append(".env file exists but OPENAI_API_KEY not properly set")
                print("✗ .env file missing API key")
    else:
        errors.append(".env file not found")
        print("✗ .env file not found")

    # Check 2: FAQ data
    print("\n[2/6] Checking FAQ data...")
    if Path("data/sample_faqs.json").exists():
        print("✓ Sample FAQ data found")
    else:
        errors.append("data/sample_faqs.json not found")
        print("✗ Sample FAQ data not found")

    # Check 3: Source files
    print("\n[3/6] Checking source files...")
    required_files = [
        "src/faq_chatbot/__init__.py",
        "src/faq_chatbot/vector_store.py",
        "src/faq_chatbot/chatbot.py",
        "src/faq_chatbot/main.py"
    ]
    missing_files = []
    for file in required_files:
        if not Path(file).exists():
            missing_files.append(file)

    if not missing_files:
        print("✓ All source files present")
    else:
        errors.append(f"Missing source files: {', '.join(missing_files)}")
        print(f"✗ Missing files: {', '.join(missing_files)}")

    # Check 4: Static files
    print("\n[4/6] Checking static files...")
    if Path("static/index.html").exists():
        print("✓ Web UI found")
    else:
        warnings.append("static/index.html not found")
        print("⚠ Web UI not found (optional)")

    # Check 5: Dependencies
    print("\n[5/6] Checking dependencies...")
    try:
        import fastapi
        import langchain
        import faiss
        import openai
        print("✓ All required packages installed")
    except ImportError as e:
        errors.append(f"Missing dependency: {e.name}")
        print(f"✗ Missing dependency: {e.name}")

    # Check 6: Vector store
    print("\n[6/6] Checking vector store...")
    if Path("data/faiss_index").exists():
        print("✓ Vector store initialized")
    else:
        warnings.append("Vector store not initialized yet")
        print("⚠ Vector store not found (run: uv run python -m src.faq_chatbot.vector_store)")

    # Summary
    print("\n" + "=" * 60)
    print("SETUP VERIFICATION SUMMARY")
    print("=" * 60)

    if not errors and not warnings:
        print("✓ All checks passed! You're ready to go!")
        print("\nNext steps:")
        print("1. If vector store not built: uv run python -m src.faq_chatbot.vector_store")
        print("2. Start the server: uv run uvicorn src.faq_chatbot.main:app --reload")
        print("3. Open web UI: http://localhost:8000/static/index.html")
        return True

    if errors:
        print(f"\n✗ {len(errors)} ERROR(S) FOUND:")
        for i, error in enumerate(errors, 1):
            print(f"  {i}. {error}")

    if warnings:
        print(f"\n⚠ {len(warnings)} WARNING(S):")
        for i, warning in enumerate(warnings, 1):
            print(f"  {i}. {warning}")

    if errors:
        print("\nPlease fix the errors above before proceeding.")
        print("Refer to README.md or QUICKSTART.md for setup instructions.")
        return False
    else:
        print("\nWarnings can be ignored, but you may need to:")
        if not Path("data/faiss_index").exists():
            print("- Build vector store: uv run python -m src.faq_chatbot.vector_store")
        return True

if __name__ == "__main__":
    success = check_setup()
    sys.exit(0 if success else 1)
