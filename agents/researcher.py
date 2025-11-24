from agents.base_agent import BaseAgent

class ResearcherAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="Alice", role="Software Researcher")

    def perform_task(self, task: str, context: str = "") -> str:
        prompt = self._build_prompt(
            task=f"Research the best software architecture and libraries for: {task}",
            context=context
        )
        prompt += "\nProvide a summary of the best practices, recommended architecture patterns, and a list of suitable libraries/frameworks."
        
        return self.llm.generate_text(prompt)
