"""
Prompt Engine - Advanced prompt engineering and management
"""

from typing import Dict, Any, List, Optional
from dataclasses import dataclass


@dataclass
class PromptTemplate:
    """Prompt template structure"""
    name: str
    template: str
    variables: List[str]
    examples: Optional[List[Dict[str, str]]] = None


class PromptEngine:
    """Advanced prompt engineering system"""
    
    def __init__(self):
        """Initialize prompt engine"""
        self.templates = {}
        self._load_default_templates()
    
    def _load_default_templates(self):
        """Load default prompt templates"""
        self.templates = {
            'explain': PromptTemplate(
                name='explain',
                template='Explain {topic} in simple terms. Use examples if helpful.',
                variables=['topic']
            ),
            'code': PromptTemplate(
                name='code',
                template='Write a Python function to {task}. Include docstring and type hints.',
                variables=['task']
            ),
            'analyze': PromptTemplate(
                name='analyze',
                template='Analyze the following data and provide insights:\n{data}',
                variables=['data']
            )
        }
    
    def create_template(
        self,
        name: str,
        template: str,
        variables: List[str],
        examples: Optional[List[Dict[str, str]]] = None
    ) -> PromptTemplate:
        """
        Create a new prompt template
        
        Args:
            name: Template name
            template: Template string with {variables}
            variables: List of variable names
            examples: Optional few-shot examples
            
        Returns:
            Created PromptTemplate
        """
        prompt_template = PromptTemplate(
            name=name,
            template=template,
            variables=variables,
            examples=examples
        )
        self.templates[name] = prompt_template
        return prompt_template
    
    def format_prompt(
        self,
        template_name: str,
        **kwargs
    ) -> str:
        """
        Format prompt from template
        
        Args:
            template_name: Name of template to use
            **kwargs: Values for template variables
            
        Returns:
            Formatted prompt string
        """
        if template_name not in self.templates:
            raise ValueError(f"Template '{template_name}' not found")
        
        template = self.templates[template_name]
        
        # Format main template
        prompt = template.template.format(**kwargs)
        
        # Add few-shot examples if available
        if template.examples:
            prompt += "\n\nExamples:\n"
            for example in template.examples:
                prompt += f"Input: {example.get('input', '')}\n"
                prompt += f"Output: {example.get('output', '')}\n\n"
        
        return prompt
    
    def optimize_prompt(
        self,
        prompt: str,
        optimization_type: str = "clarity"
    ) -> str:
        """
        Optimize prompt for better results
        
        Args:
            prompt: Original prompt
            optimization_type: Type of optimization (clarity, specificity, etc.)
            
        Returns:
            Optimized prompt
        """
        optimizations = {
            'clarity': self._optimize_clarity,
            'specificity': self._optimize_specificity,
            'chain_of_thought': self._optimize_chain_of_thought
        }
        
        optimizer = optimizations.get(optimization_type, lambda x: x)
        return optimizer(prompt)
    
    def _optimize_clarity(self, prompt: str) -> str:
        """Optimize for clarity"""
        return f"Please provide a clear and concise answer to the following:\n\n{prompt}"
    
    def _optimize_specificity(self, prompt: str) -> str:
        """Optimize for specificity"""
        return f"Please provide a specific and detailed answer to:\n\n{prompt}"
    
    def _optimize_chain_of_thought(self, prompt: str) -> str:
        """Optimize for chain-of-thought reasoning"""
        return f"Let's think step by step:\n\n{prompt}\n\nPlease show your reasoning process."


def create_prompt_engine() -> PromptEngine:
    """
    Convenience function to create prompt engine
    
    Returns:
        PromptEngine instance
    """
    return PromptEngine()

