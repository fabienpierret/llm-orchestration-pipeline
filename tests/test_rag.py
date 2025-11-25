"""
Tests for RAG system
"""

import pytest
from pathlib import Path
import tempfile
from src.rag_system import RAGSystem, DocumentChunk


class TestRAGSystem:
    """Test cases for RAGSystem"""
    
    def test_initialization(self):
        """Test RAG system initialization"""
        rag = RAGSystem()
        
        assert rag is not None
        assert rag.chunk_size == 1000
        assert rag.chunk_overlap == 200
    
    def test_document_chunk(self):
        """Test document chunk creation"""
        chunk = DocumentChunk(
            text="Test document chunk",
            metadata={'source': 'test.txt'}
        )
        
        assert chunk.text == "Test document chunk"
        assert chunk.metadata['source'] == 'test.txt'
        assert chunk.id is not None
    
    def test_ingest_documents(self):
        """Test document ingestion"""
        rag = RAGSystem()
        
        # Create temporary directory with test document
        with tempfile.TemporaryDirectory() as tmpdir:
            test_file = Path(tmpdir) / "test.txt"
            test_file.write_text("This is a test document. " * 100)
            
            chunks = rag.ingest_documents(tmpdir)
            
            assert chunks > 0
            assert len(rag.chunks) > 0
    
    def test_query(self):
        """Test RAG query"""
        rag = RAGSystem()
        
        # Add some test chunks
        rag.chunks = [
            DocumentChunk("Machine learning is a subset of AI.", {'source': 'doc1.txt'}),
            DocumentChunk("Data engineering involves ETL pipelines.", {'source': 'doc2.txt'})
        ]
        rag._generate_embeddings()
        
        response = rag.query(
            "What is machine learning?",
            model="gpt-4",
            top_k=1
        )
        
        assert response is not None
        assert 'query' in response
        assert 'response' in response
        assert 'context_chunks' in response


if __name__ == '__main__':
    pytest.main([__file__, '-v'])

