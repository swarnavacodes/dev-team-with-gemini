from agents.base_agent import BaseAgent

class MarketResearcherAgent(BaseAgent):
    """
    Market Researcher Agent - Validates business ideas and provides market insights
    """
    
    def __init__(self):
        super().__init__(name="Alex", role="Market Researcher")
    
    def perform_task(self, business_idea: str, context: str = "") -> str:
        prompt = self._build_prompt(
            task=f"Conduct market research for: {business_idea}",
            context=context
        )
        
        prompt += """
        As a Market Researcher, provide a comprehensive market analysis to validate this business idea.
        
        # Market Research Report
        
        ## 1. MARKET ANALYSIS
        - Market size and growth trends
        - Target customer segments
        - Geographic considerations
        - Market maturity and saturation
        
        ## 2. COMPETITIVE LANDSCAPE
        Identify top 3-5 competitors:
        
        ### Competitor 1: [Name]
        - Strengths:
        - Weaknesses:
        - Market share:
        - Pricing strategy:
        
        ### Competitor 2: [Name]
        ...
        
        ## 3. CUSTOMER PERSONAS
        
        ### Primary Persona: [Name]
        - Demographics:
        - Behaviors:
        - Pain points:
        - Needs:
        - Willingness to pay:
        
        ### Secondary Persona: [Name]
        ...
        
        ## 4. BUSINESS VIABILITY ASSESSMENT
        
        ### Revenue Potential
        - Estimated market size: $X
        - Target market share: Y%
        - Projected revenue (Year 1): $Z
        
        ### Cost Structure
        - Development costs:
        - Operating costs:
        - Marketing costs:
        
        ### Key Risks
        1. [Risk 1]
        2. [Risk 2]
        3. [Risk 3]
        
        ### Success Factors
        1. [Factor 1]
        2. [Factor 2]
        3. [Factor 3]
        
        ## 5. RECOMMENDATIONS
        
        ### Market Entry Strategy
        - Recommended approach:
        - Target segment to start:
        - Geographic focus:
        
        ### Differentiation Opportunities
        - Gap in market:
        - Unique value proposition:
        - Competitive advantages:
        
        ### MVP Features (Must-Have)
        1. [Feature 1]
        2. [Feature 2]
        3. [Feature 3]
        
        ### Go-to-Market Approach
        - Launch strategy:
        - Marketing channels:
        - Partnership opportunities:
        
        ## 6. VERDICT
        
        **Recommendation**: [Proceed / Proceed with caution / Do not proceed]
        
        **Rationale**: [Explanation]
        
        **Next Steps**:
        1. [Step 1]
        2. [Step 2]
        3. [Step 3]
        """
        
        return self.llm.generate_text(prompt)
