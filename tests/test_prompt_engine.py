"""
Tests for prompt engine
"""

import pytest
from src.prompt_engine import PromptEngine, PromptTemplate


class TestPromptEngine:
    """Test cases for PromptEngine"""
    
    def test_initialization(self):
        """Test prompt engine initialization"""
        engine = PromptEngine()
        
        assert engine is not None
        assert len(engine.templates) > 0
    
    def test_create_template(self):
        """Test creating a new template"""
        engine = PromptEngine()
        
        template = engine.create_template(
            name='test',
            template='Test {variable}',
            variables=['variable']
        )
        
        assert template.name == 'test'
        assert 'variable' in template.variables
    
    def test_format_prompt(self):
        """Test formatting prompt from template"""
        engine = PromptEngine()
        
        prompt = engine.format_prompt(
            'explain',
            topic='Python'
        )
        
        assert 'Python' in prompt
        assert 'Explain' in prompt
    
    def test_optimize_prompt(self):
        """Test prompt optimization"""
        engine = PromptEngine()
        
        original = "What is Python?"
        optimized = engine.optimize_prompt(original, optimization_type="clarity")
        
        assert optimized is not None
        assert len(optimized) > len(original)


if __name__ == '__main__':
    pytest.main([__file__, '-v'])

