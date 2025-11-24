from agents.base_agent import BaseAgent

class ProductOwnerAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="Sarah", role="Product Owner")

    def perform_task(self, task: str, context: str = "") -> str:
        prompt = self._build_prompt(
            task=f"Analyze requirements and create user stories for: {task}",
            context=context
        )
        prompt += """
        As a Product Owner, your job is to:
        1. Break down the requirements into Epics
        2. Create detailed User Stories with acceptance criteria
        3. Prioritize stories (High/Medium/Low)
        4. Identify dependencies between stories
        
        Format your output as follows:
        
        # User Stories
        
        ## Epic 1: [Epic Name]
        
        ### User Story 1.1: [Story Title]
        **As a** [user type]
        **I want** [goal]
        **So that** [benefit]
        
        **Acceptance Criteria:**
        - [ ] Criterion 1
        - [ ] Criterion 2
        
        **Priority:** High/Medium/Low
        **Dependencies:** None or list of dependencies
        
        Continue this format for all stories.
        """
        
        return self.llm.generate_text(prompt)
