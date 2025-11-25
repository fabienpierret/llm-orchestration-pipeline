"""
Tests for LLM orchestrator
"""

import pytest
from src.llm_orchestrator import LLMOrchestrator, LLMModel


class TestLLMOrchestrator:
    """Test cases for LLMOrchestrator"""
    
    def test_initialization(self):
        """Test orchestrator initialization"""
        orchestrator = LLMOrchestrator()
        
        assert orchestrator is not None
        assert orchestrator.api_keys is not None
    
    def test_generate(self):
        """Test basic generation"""
        orchestrator = LLMOrchestrator()
        
        response = orchestrator.generate(
            prompt="Test prompt",
            model="gpt-4"
        )
        
        assert response is not None
        assert 'model' in response
        assert 'response' in response
        assert response['model'] == 'gpt-4'
    
    def test_compare_models(self):
        """Test model comparison"""
        orchestrator = LLMOrchestrator()
        
        responses = orchestrator.compare_models(
            prompt="Test prompt",
            models=["gpt-4", "claude"]
        )
        
        assert responses is not None
        assert len(responses) == 2
        assert 'gpt-4' in responses
        assert 'claude' in responses
    
    def test_batch_generate(self):
        """Test batch generation"""
        orchestrator = LLMOrchestrator()
        
        prompts = ["Prompt 1", "Prompt 2", "Prompt 3"]
        responses = orchestrator.batch_generate(prompts, model="gpt-4")
        
        assert len(responses) == 3
        assert all('response' in r for r in responses)


if __name__ == '__main__':
    pytest.main([__file__, '-v'])

