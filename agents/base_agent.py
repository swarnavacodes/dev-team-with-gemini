from abc import ABC, abstractmethod
from utils.llm_client import LLMClient

class BaseAgent(ABC):
    def __init__(self, name: str, role: str):
        self.name = name
        self.role = role
        self.llm = LLMClient()

    def _build_prompt(self, task: str, context: str = "") -> str:
        """Constructs the prompt for the agent."""
        return f"""
        You are a {self.role} named {self.name}.
        
        Your Goal: {task}
        
        Context:
        {context}
        
        Please provide your output in a clear, structured format.
        """

    @abstractmethod
    def perform_task(self, task: str, context: str = "") -> str:
        """Abstract method to perform the assigned task."""
        pass
