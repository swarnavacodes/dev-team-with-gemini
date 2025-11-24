from utils.llm_client import LLMClient
import re

class ProjectNamer:
    def __init__(self):
        self.llm = LLMClient()
    
    def generate_project_name(self, task: str) -> str:
        """Generates a concise, relevant project folder name using LLM."""
        prompt = f"""
        Given this software development task: "{task}"
        
        Generate a short, descriptive folder name (2-4 words max) for this project.
        Rules:
        - Use lowercase with hyphens (kebab-case)
        - Be specific and descriptive
        - No special characters except hyphens
        - Maximum 40 characters
        
        Examples:
        - "Create a simple todo app" -> "todo-app"
        - "Build a weather dashboard in React" -> "weather-dashboard"
        - "Make a snake game in Python" -> "snake-game"
        
        Respond with ONLY the folder name, nothing else.
        """
        
        name = self.llm.generate_text(prompt).strip()
        
        # Sanitize the output just in case
        name = re.sub(r'[^a-z0-9\-]', '', name.lower())
        name = name[:40]  # Limit length
        
        # Fallback if LLM returns empty
        if not name:
            name = re.sub(r'[^a-zA-Z0-9]', '_', task).lower()[:50]
        
        return name
