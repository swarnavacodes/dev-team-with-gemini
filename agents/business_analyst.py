from agents.base_agent import BaseAgent

class BusinessAnalystAgent(BaseAgent):
    """
    Business Analyst Agent - Creates detailed requirements for specific domains/services
    """
    
    def __init__(self, domain: str = ""):
        super().__init__(name=f"{domain} Business Analyst" if domain else "Business Analyst", 
                        role="Business Analyst")
        self.domain = domain
    
    def perform_task(self, business_architecture: str, context: str = "") -> str:
        domain_context = f" for {self.domain}" if self.domain else ""
        
        prompt = self._build_prompt(
            task=f"Create detailed business requirements{domain_context}",
            context=f"Business Architecture:\n{business_architecture}\n\n{context}"
        )
        
        prompt += f"""
        As a Business Analyst, create detailed requirements{domain_context}.
        
        # Business Requirements Document{domain_context}
        
        ## 1. EXECUTIVE SUMMARY
        - Purpose of this {self.domain if self.domain else "system"}
        - Key objectives
        - Target users
        - Success criteria
        
        ## 2. FUNCTIONAL REQUIREMENTS
        
        ### Core Features
        
        #### Feature 1: [Name]
        - **Description**: [What it does]
        - **User Story**: As a [user], I want to [action] so that [benefit]
        - **Business Value**: [Why it matters]
        - **Priority**: [High/Medium/Low]
        
        #### Feature 2: [Name]
        ...
        
        ### User Workflows
        
        #### Workflow 1: [Name]
        1. User [action]
        2. System [response]
        3. User [action]
        4. System [response]
        
        **Success Path**: [Description]
        **Alternative Paths**: [Description]
        **Error Paths**: [Description]
        
        ## 3. USE CASE SCENARIOS
        
        ### Use Case 1: [Name]
        
        **Actor**: [Who]
        **Preconditions**: [What must be true]
        **Trigger**: [What starts this]
        
        **Main Flow**:
        1. [Step 1]
        2. [Step 2]
        3. [Step 3]
        
        **Alternative Flows**:
        - [Alt 1]: [Description]
        - [Alt 2]: [Description]
        
        **Exception Flows**:
        - [Exception 1]: [How to handle]
        - [Exception 2]: [How to handle]
        
        **Postconditions**: [What is true after]
        
        ### Use Case 2: [Name]
        ...
        
        ## 4. BUSINESS RULES
        
        ### Validation Rules
        1. **[Rule Name]**: [Description]
           - Example: Order total must be > $10
           - Rationale: [Why]
        
        2. **[Rule Name]**: [Description]
        
        ### Processing Rules
        1. **[Rule Name]**: [Description]
        2. **[Rule Name]**: [Description]
        
        ### Authorization Rules
        1. **[Rule Name]**: [Description]
        2. **[Rule Name]**: [Description]
        
        ## 5. DATA REQUIREMENTS
        
        ### Key Entities
        
        #### Entity 1: [Name]
        - **Attributes**:
          - [Attribute 1]: [Type] - [Description]
          - [Attribute 2]: [Type] - [Description]
        - **Relationships**: [To other entities]
        - **Business Rules**: [Constraints]
        
        #### Entity 2: [Name]
        ...
        
        ## 6. SUCCESS METRICS (KPIs)
        
        ### Business Metrics
        - **[Metric 1]**: [Description]
          - Target: [Value]
          - Measurement: [How to measure]
        
        - **[Metric 2]**: [Description]
          - Target: [Value]
          - Measurement: [How to measure]
        
        ### User Experience Metrics
        - **[Metric 1]**: [Description]
        - **[Metric 2]**: [Description]
        
        ### Operational Metrics
        - **[Metric 1]**: [Description]
        - **[Metric 2]**: [Description]
        
        ## 7. ACCEPTANCE CRITERIA
        
        ### Definition of Done
        - [ ] [Criterion 1]
        - [ ] [Criterion 2]
        - [ ] [Criterion 3]
        
        ### Quality Standards
        - Performance: [Requirements]
        - Reliability: [Requirements]
        - Usability: [Requirements]
        
        ### Compliance Requirements
        - [Requirement 1]
        - [Requirement 2]
        
        ## 8. ASSUMPTIONS AND CONSTRAINTS
        
        ### Assumptions
        1. [Assumption 1]
        2. [Assumption 2]
        
        ### Constraints
        1. [Constraint 1]
        2. [Constraint 2]
        
        ## 9. DEPENDENCIES
        
        ### External Dependencies
        - [Dependency 1]: [Description]
        - [Dependency 2]: [Description]
        
        ### Internal Dependencies
        - [Dependency 1]: [Description]
        - [Dependency 2]: [Description]
        """
        
        return self.llm.generate_text(prompt)
