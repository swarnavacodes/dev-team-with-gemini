from agents.base_agent import BaseAgent

class BusinessArchitectAgent(BaseAgent):
    """
    Business Architect Agent - Designs business processes and capabilities
    """
    
    def __init__(self):
        super().__init__(name="Sarah", role="Business Architect")
    
    def perform_task(self, market_research: str, context: str = "") -> str:
        prompt = self._build_prompt(
            task="Design business architecture based on market research",
            context=f"Market Research:\n{market_research}\n\n{context}"
        )
        
        prompt += """
        As a Business Architect, design the business architecture for this system.
        
        # Business Architecture Document
        
        ## 1. BUSINESS CAPABILITY MAP
        
        Organize capabilities into layers:
        
        ### Customer-Facing Capabilities
        - [Capability 1]: [Description]
        - [Capability 2]: [Description]
        - [Capability 3]: [Description]
        
        ### Operational Capabilities
        - [Capability 1]: [Description]
        - [Capability 2]: [Description]
        - [Capability 3]: [Description]
        
        ### Support Capabilities
        - [Capability 1]: [Description]
        - [Capability 2]: [Description]
        
        ## 2. PROCESS FLOWS
        
        ### Primary Process: [Name] (e.g., Order-to-Delivery)
        
        **Steps**:
        1. [Step 1]
           - Actor: [Who]
           - Action: [What]
           - System: [Which system/app]
        
        2. [Step 2]
           ...
        
        **Decision Points**:
        - [Decision 1]: [Options]
        - [Decision 2]: [Options]
        
        **Exception Handling**:
        - [Exception 1]: [How to handle]
        - [Exception 2]: [How to handle]
        
        ### Secondary Process: [Name]
        ...
        
        ## 3. STAKEHOLDER MAP
        
        ### External Stakeholders
        - **[Stakeholder 1]**: [Role and needs]
        - **[Stakeholder 2]**: [Role and needs]
        
        ### Internal Stakeholders
        - **[Stakeholder 1]**: [Role and needs]
        - **[Stakeholder 2]**: [Role and needs]
        
        ## 4. VALUE STREAMS
        
        ### Customer Value Stream
        - Value proposition:
        - Key touchpoints:
        - Success metrics:
        
        ### Operational Value Stream
        - Operational goals:
        - Efficiency metrics:
        - Quality metrics:
        
        ## 5. BUSINESS RULES
        
        ### Validation Rules
        1. [Rule 1]
        2. [Rule 2]
        
        ### Pricing Rules
        1. [Rule 1]
        2. [Rule 2]
        
        ### Operational Rules
        1. [Rule 1]
        2. [Rule 2]
        
        ## 6. SERVICE/DOMAIN DECOMPOSITION
        
        Based on capabilities and processes, identify logical services/domains:
        
        ### Service 1: [Name]
        - **Purpose**: [What it does]
        - **Capabilities**: [List]
        - **Stakeholders**: [Who uses it]
        - **Data owned**: [What data]
        
        ### Service 2: [Name]
        ...
        
        ### Service 3: [Name]
        ...
        
        **Rationale for decomposition**: [Why these boundaries make sense]
        
        ## 7. SUCCESS METRICS
        
        ### Business KPIs
        - [KPI 1]: [Target]
        - [KPI 2]: [Target]
        - [KPI 3]: [Target]
        
        ### Operational KPIs
        - [KPI 1]: [Target]
        - [KPI 2]: [Target]
        """
        
        return self.llm.generate_text(prompt)
