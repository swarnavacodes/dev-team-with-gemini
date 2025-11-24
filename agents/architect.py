from agents.base_agent import BaseAgent

class ArchitectAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="David", role="Software Architect")

    def perform_task(self, task: str, context: str = "") -> str:
        """Default perform_task - delegates to create_hld"""
        return self.create_hld(task, context)

    def create_hld(self, task: str, context: str = "") -> str:
        """Create High-Level Design"""
        prompt = self._build_prompt(
            task=f"Create a High-Level Design (HLD) for: {task}",
            context=context
        )
        prompt += """
        As a Software Architect, create a comprehensive High-Level Design document that includes:
        
        # High-Level Design
        
        ## 1. System Overview
        Brief description of the system and its purpose.
        
        ## 2. Architecture Pattern
        Specify the architectural pattern (e.g., MVC, Microservices, Layered, etc.)
        
        ## 3. Technology Stack
        - Frontend: [technologies]
        - Backend: [technologies]
        - Database: [technology]
        - Infrastructure: [Docker, cloud services, etc.]
        
        ## 4. System Components
        List and describe major components/modules:
        - Component 1: Description
        - Component 2: Description
        
        ## 5. Component Diagram
        Describe how components interact (use text-based diagram or description)
        
        ## 6. Data Flow
        Describe how data flows through the system
        
        ## 7. External Dependencies
        List any third-party services, APIs, or libraries
        
        ## 8. Security Considerations
        Authentication, authorization, data protection
        
        ## 9. Scalability & Performance
        How the system will handle growth
        """
        
        return self.llm.generate_text(prompt)
    
    def create_lld(self, task: str, context: str = "") -> str:
        """Create Low-Level Design"""
        prompt = self._build_prompt(
            task=f"Create a Low-Level Design (LLD) for: {task}",
            context=context
        )
        prompt += """
        As a Software Architect, create a detailed Low-Level Design document that includes:
        
        # Low-Level Design
        
        ## 1. Component Details
        
        ### Component 1: [Name]
        **Purpose:** What this component does
        **Responsibilities:** Specific tasks
        **Interfaces:** APIs it exposes
        **Dependencies:** What it depends on
        
        ## 2. Data Models
        
        ### Model 1: [Name]
        ```
        {
          field1: type,
          field2: type,
          ...
        }
        ```
        **Validations:** List validation rules
        
        ## 3. API Specifications
        
        ### Endpoint: [Method] /api/path
        **Description:** What it does
        **Request:**
        ```json
        {
          "param": "value"
        }
        ```
        **Response:**
        ```json
        {
          "result": "value"
        }
        ```
        **Error Handling:** Possible errors and codes
        
        ## 4. Database Schema
        Detailed table/collection structures with relationships
        
        ## 5. Business Logic
        Detailed algorithms and workflows for complex operations
        
        ## 6. Error Handling Strategy
        How errors are caught, logged, and reported
        
        ## 7. Testing Strategy
        Unit tests, integration tests, E2E tests
        """
        
        return self.llm.generate_text(prompt)
