"""
Basic usage examples for LLM Orchestration Pipeline
"""

from src.llm_orchestrator import LLMOrchestrator
from src.prompt_engine import PromptEngine
from src.rag_system import RAGSystem


def example_basic_generation():
    """Example: Basic LLM generation"""
    print("=== Basic LLM Generation ===")
    
    orchestrator = LLMOrchestrator()
    
    # Generate with GPT-4
    response = orchestrator.generate(
        model="gpt-4",
        prompt="Explain machine learning in simple terms"
    )
    
    print(f"Model: {response['model']}")
    print(f"Response: {response['response']}")
    print(f"Tokens: {response['tokens_used']}")
    print()


def example_model_comparison():
    """Example: Compare multiple models"""
    print("=== Model Comparison ===")
    
    orchestrator = LLMOrchestrator()
    
    responses = orchestrator.compare_models(
        prompt="What is data engineering?",
        models=["gpt-4", "claude", "gemini"]
    )
    
    for model, response in responses.items():
        print(f"{model}: {response['response'][:100]}...")
    print()


def example_prompt_engineering():
    """Example: Prompt engineering"""
    print("=== Prompt Engineering ===")
    
    engine = PromptEngine()
    
    # Use template
    prompt = engine.format_prompt(
        'explain',
        topic='quantum computing'
    )
    
    print(f"Formatted prompt: {prompt}")
    
    # Optimize prompt
    optimized = engine.optimize_prompt(
        "What is Python?",
        optimization_type="chain_of_thought"
    )
    
    print(f"Optimized prompt: {optimized}")
    print()


def example_rag():
    """Example: RAG system"""
    print("=== RAG System ===")
    
    rag = RAGSystem()
    
    # Ingest documents (if documents directory exists)
    try:
        chunks = rag.ingest_documents("documents/")
        print(f"Ingested {chunks} chunks")
        
        # Query with context
        response = rag.query(
            "What are the key features?",
            model="gpt-4",
            top_k=3
        )
        
        print(f"Query: {response['query']}")
        print(f"Response: {response['response']}")
        print(f"Sources: {response['sources']}")
    except FileNotFoundError:
        print("Documents directory not found. Skipping RAG example.")
    print()


if __name__ == '__main__':
    print("LLM Orchestration Pipeline - Examples\n")
    
    example_basic_generation()
    example_model_comparison()
    example_prompt_engineering()
    example_rag()
    
    print("✅ Examples completed!")

