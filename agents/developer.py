from agents.base_agent import BaseAgent

class DeveloperAgent(BaseAgent):
    def __init__(self, knowledge_base=None):
        super().__init__(name="Emily", role="Software Developer")
        self.kb = knowledge_base

    def perform_task(self, task: str, context: str = "", tech_stack_name: str = None, feedback: str = None) -> str:
        prompt = self._build_prompt(
            task=f"Write production-quality code for: {task}",
            context=context
        )
        
        # Add knowledge base guidance if available
        if self.kb and tech_stack_name:
            prompt += self._add_kb_guidance(tech_stack_name, feedback)
        
        prompt += """
        As a Software Developer, write complete, production-ready code based on the technical plan provided.
        
        CRITICAL FORMATTING RULES:
        1. You MUST use this exact format for EVERY file:
        
        ### path/to/filename.ext
        ```language
        code content here
        ```
        
        2. Code Quality Requirements:
           - Add proper error handling (try-catch blocks)
           - Validate all user inputs
           - Use environment variables for configuration
           - Add meaningful comments for complex logic
           - Follow the language/framework best practices
        
        3. CRITICAL: NO PARTIAL IMPLEMENTATIONS
           - Every feature must be COMPLETE or OMITTED
           - NO placeholder code like "// TODO: implement"
           - NO stub functions that throw "Not implemented"
           - If you can't implement it fully, DON'T include it
        
        4. Example Output Format:
        
        ### client/package.json
        ```json
        {
          "name": "app-name",
          "version": "1.0.0",
          "dependencies": {
            "react": "^18.2.0"
          }
        }
        ```
        
        ### client/src/App.js
        ```javascript
        import React from 'react';
        
        function App() {
          return <div>Hello World</div>;
        }
        
        export default App;
        ```
        
        Remember: Generate ALL files needed for a working application!
        """
        
        return self.llm.generate_text(prompt)
    
    def _add_kb_guidance(self, tech_stack_name: str, feedback: str = None) -> str:
        """Add knowledge base guidance to prompt"""
        guidance = "\n\n" + "="*70 + "\n"
        guidance += "KNOWLEDGE BASE GUIDANCE\n"
        guidance += "="*70 + "\n\n"
        
        # Get tech stack
        tech_stack = self.kb.get_tech_stack(tech_stack_name)
        if not tech_stack:
            return ""
        
        # Add configuration checklist
        guidance += self._add_configuration_checklist(tech_stack)
        
        # Add feedback section if provided
        if feedback:
            guidance += self._add_feedback_section(feedback)
        
        # Add role guidelines
        role_guidelines = self.kb.get_role_guidelines("Developer", tech_stack_name)
        if role_guidelines:
            guidance += self._add_role_guidelines(role_guidelines)
        
        return guidance
    
    def _add_configuration_checklist(self, tech_stack: dict) -> str:
        """Extract mandatory files from tech stack"""
        checklist = "\nCRITICAL CONFIGURATION CHECKLIST:\n"
        checklist += "You MUST create ALL of these files:\n\n"
        
        # Frontend files
        for file_info in tech_stack.get('frontend', {}).get('required_files', []):
            checklist += f"✓ {file_info['path']}\n"
            if 'must_contain' in file_info:
                for content in file_info['must_contain']:
                    checklist += f"  Must contain: {content}\n"
        
        # Backend files
        for file_info in tech_stack.get('backend', {}).get('required_files', []):
            checklist += f"✓ {file_info['path']}\n"
            if 'must_contain' in file_info:
                for content in file_info['must_contain']:
                    checklist += f"  Must contain: {content}\n"
        
        # Infrastructure files
        for file_info in tech_stack.get('infrastructure', {}).get('required_files', []):
            checklist += f"✓ {file_info['path']}\n"
        
        return checklist + "\n"
    
    def _add_feedback_section(self, feedback: str) -> str:
        """Parse and format Senior Dev feedback"""
        section = "\nSENIOR DEV FEEDBACK TO ADDRESS:\n"
        section += "You MUST fix ALL of these issues:\n\n"
        section += feedback + "\n\n"
        section += "For EACH issue above:\n"
        section += "1. Locate the problematic code/file\n"
        section += "2. Implement the COMPLETE fix\n"
        section += "3. Verify the fix addresses the root cause\n\n"
        return section
    
    def _add_role_guidelines(self, guidelines: dict) -> str:
        """Add role-specific guidelines from KB"""
        section = "\nCOMMON MISTAKES TO AVOID:\n"
        
        for mistake in guidelines.get('common_mistakes_to_avoid', []):
            section += f"\n❌ {mistake['mistake']}\n"
            section += f"   Solution: {mistake['solution']}\n"
        
        return section + "\n"
