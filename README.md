# LLM Integration Pipeline

**Production-ready system for integrating and managing multiple Large Language Models (GPT-4, Claude, Gemini) with advanced prompt engineering and RAG (Retrieval Augmented Generation). Demonstrates API integration, prompt optimization, and LLM system architecture skills for 2025 job market.**

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://www.python.org/)
[![Tests](https://github.com/fabienpierret/llm-orchestration-pipeline/workflows/CI/badge.svg)](https://github.com/fabienpierret/llm-orchestration-pipeline/actions)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

---

## 🎯 Overview

LLM Orchestration Pipeline is a production-ready system for orchestrating multiple Large Language Models (LLMs) including GPT-4, Claude, and Gemini. It demonstrates advanced prompt engineering, RAG capabilities, and multi-model orchestration - key skills for AI/ML roles in 2025.

**Key Highlights** :
- ✅ **Multi-LLM Integration** : Integrates GPT-4, Claude, and Gemini APIs with unified interface
- ✅ **Prompt Engineering** : Advanced prompt optimization, templates, and few-shot learning
- ✅ **RAG (Retrieval Augmented Generation)** : Document ingestion, vector search, and context injection
- ✅ **Model Comparison** : Compare and evaluate outputs from multiple LLMs
- ✅ **Production-Ready** : Error handling, retry logic, rate limiting, cost tracking

---

## 🛠️ Technologies

- **Python** 3.11+
- **OpenAI API** (GPT-4)
- **Anthropic API** (Claude)
- **Google Gemini API**
- **LangChain** (Orchestration framework)
- **Pinecone/Weaviate** (Vector databases for RAG)
- **FastAPI** (API server)

---

## 📊 Architecture

```
┌─────────────────────────────────────────────────────────────┐
│              LLM Orchestration Pipeline                      │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌──────────────┐    ┌──────────────┐    ┌──────────────┐  │
│  │   GPT-4      │    │   Claude    │    │   Gemini     │  │
│  │   (OpenAI)   │    │ (Anthropic) │    │  (Google)    │  │
│  └──────┬───────┘    └──────┬──────┘    └──────┬───────┘  │
│         │                   │                   │           │
│         └───────────────────┼───────────────────┘           │
│                             ▼                                │
│                    ┌──────────────┐                         │
│                    │ Orchestrator │                         │
│                    │  (LangChain) │                         │
│                    └──────┬───────┘                         │
│                           │                                  │
│         ┌─────────────────┼─────────────────┐                │
│         │                 │                 │                │
│         ▼                 ▼                 ▼                │
│  ┌──────────┐    ┌──────────┐    ┌──────────┐             │
│  │  Prompt  │    │   RAG    │    │  Model   │             │
│  │  Engine  │    │  System  │    │ Compare  │             │
│  └──────────┘    └──────────┘    └──────────┘             │
└─────────────────────────────────────────────────────────────┘
```

---

## 🚀 Key Features

### **1. Multi-LLM API Integration**
- Integration with OpenAI, Anthropic, and Google APIs
- Unified interface for all models
- Model comparison and selection
- Fallback mechanisms and error handling

### **2. Prompt Engineering**
- Prompt templates and management
- Prompt optimization
- Few-shot learning examples
- Chain-of-thought prompting

### **3. RAG (Retrieval Augmented Generation)**
- Document ingestion and chunking
- Vector embeddings (OpenAI, Cohere)
- Semantic search
- Context injection into prompts

### **4. Production Features**
- Error handling and retry logic
- Rate limiting
- Cost tracking
- Response caching
- Logging and monitoring

---

## 💻 Usage

### Basic Example

```python
from llm_orchestrator import LLMOrchestrator

# Initialize orchestrator
orchestrator = LLMOrchestrator()

# Use GPT-4
response = orchestrator.generate(
    model="gpt-4",
    prompt="Explain quantum computing in simple terms"
)

# Use Claude
response = orchestrator.generate(
    model="claude",
    prompt="Write a Python function to sort a list"
)

# Compare models
responses = orchestrator.compare_models(
    prompt="What is machine learning?",
    models=["gpt-4", "claude", "gemini"]
)
```

### RAG Example

```python
from llm_orchestrator import RAGSystem

# Initialize RAG system
rag = RAGSystem()

# Ingest documents
rag.ingest_documents("documents/")

# Query with context
response = rag.query(
    "What are the key features of the system?",
    model="gpt-4",
    top_k=3
)
```

---

## 🧪 Testing

```bash
# Install dependencies
pip install -r requirements.txt

# Run tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=src --cov-report=html
```

---

## 🐳 Docker

```bash
# Build Docker image
docker build -t llm-orchestration-pipeline .

# Run with Docker Compose
docker-compose up
```

---

## 📝 Status

**Phase** : Completed - Production-ready LLM orchestration system

**Completed** :
- ✅ Multi-LLM support (GPT-4, Claude, Gemini)
- ✅ Prompt engineering framework
- ✅ RAG system with vector search
- ✅ Model comparison utilities
- ✅ Production features (error handling, retry, rate limiting)
- ✅ Unit tests with pytest
- ✅ CI/CD with GitHub Actions
- ✅ Docker containerization

---

## 🔗 Links

- **Portfolio** : [fabienpierret.github.io](https://fabienpierret.github.io)
- **Author** : [Fabien Pierret](https://github.com/fabienpierret)

---

## 📄 License

MIT License - See LICENSE file for details

---

**Built with ❤️ for demonstrating LLM orchestration and AI/ML capabilities (2025 job market)**

