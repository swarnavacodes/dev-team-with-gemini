from agents.base_agent import BaseAgent

class SeniorDevAgent(BaseAgent):
    def __init__(self, knowledge_base=None):
        super().__init__(name="Michael", role="Senior Software Engineer")
        self.kb = knowledge_base
        self.strictness_level = "high"

    def perform_task(self, task: str, context: str = "") -> str:
        prompt = self._build_prompt(
            task=f"Create a detailed technical implementation plan for: {task}",
            context=context
        )
        prompt += """
        As a Senior Software Engineer, create a comprehensive technical implementation plan based on the HLD and LLD provided.
        
        # Technical Implementation Plan
        
        ## 1. Project Structure
        ```
        project-name/
        ├── client/          # Frontend application
        │   ├── public/
        │   ├── src/
        │   │   ├── components/
        │   │   ├── services/
        │   │   ├── utils/
        │   │   └── App.js
        │   └── package.json
        ├── server/          # Backend application
        │   ├── controllers/
        │   ├── models/
        │   ├── routes/
        │   ├── config/
        │   └── app.js
        ├── docker-compose.yml
        └── README.md
        ```
        
        ## 2. Implementation Order
        List files in the order they should be implemented:
        1. Database models
        2. API routes
        3. Controllers
        4. Frontend services
        5. UI components
        
        ## 3. Dependencies & Libraries
        
        ### Frontend
        - Library 1: Purpose
        - Library 2: Purpose
        
        ### Backend
        - Library 1: Purpose
        - Library 2: Purpose
        
        ## 4. Configuration Files Needed
        - `.env.example` - Environment variables template
        - `docker-compose.yml` - Container orchestration
        - `package.json` - Dependencies for both client and server
        - `.gitignore` - Files to ignore
        
        ## 5. Key Implementation Details
        
        ### Component 1
        - File: path/to/file.js
        - Purpose: What it does
        - Key functions: List main functions
        - Dependencies: What it imports
        
        ## 6. Error Handling Strategy
        - Input validation approach
        - Error response format
        - Logging strategy
        
        ## 7. Testing Approach
        - Unit tests for business logic
        - Integration tests for API
        - E2E tests for critical flows
        """
        
        return self.llm.generate_text(prompt)
    
    def review_code(self, project_title: str, technical_plan: str, code_output: str) -> dict:
        """
        Review Developer's code for completeness and quality
        Returns: dict with {approved: bool, issues: list, feedback: str}
        """
        prompt = self._build_prompt(
            task=f"Review the code implementation for: {project_title}",
            context=f"Technical Plan:\n{technical_plan}\n\nGenerated Code:\n{code_output}"
        )
        prompt += """
        As a Senior Developer, perform a thorough code review to ensure the Developer followed the technical plan correctly.
        
        # Code Review Checklist
        
        ## 1. Configuration Files
        Check if ALL required configuration files are present:
        - [ ] tailwind.config.js (if Tailwind CSS is specified)
        - [ ] postcss.config.js (if Tailwind CSS is specified)
        - [ ] .env.example (environment variables template)
        - [ ] docker-compose.yml (if Docker is specified)
        - [ ] package.json for client AND server
        - [ ] Any framework-specific config files
        
        ## 2. Dependency Configuration
        For each major dependency (Tailwind, React, Express, etc.):
        - [ ] Is it listed in package.json?
        - [ ] Is it properly configured?
        - [ ] Are setup files present?
        
        ## 3. Tailwind CSS Specific (CRITICAL)
        If Tailwind CSS is mentioned in requirements:
        - [ ] tailwind.config.js exists with proper content paths
        - [ ] postcss.config.js exists with Tailwind plugin
        - [ ] index.css imports Tailwind directives (@tailwind base, components, utilities)
        - [ ] Components use Tailwind classes (not just plain HTML)
        
        ## 4. Code Quality
        - [ ] Follows the technical plan structure
        - [ ] Proper error handling
        - [ ] Input validation present
        - [ ] Environment variables used correctly
        
        ## 5. Completeness
        - [ ] All features from technical plan implemented
        - [ ] All API endpoints defined
        - [ ] All UI components created
        
        # Output Format
        
        Provide your review in this EXACT format:
        
        ## REVIEW STATUS: [APPROVED/REJECTED]
        
        ## CRITICAL ISSUES (Must Fix)
        1. [Issue description]
        2. [Issue description]
        
        ## MEDIUM ISSUES (Should Fix)
        1. [Issue description]
        
        ## MINOR ISSUES (Nice to Have)
        1. [Issue description]
        
        ## FEEDBACK FOR DEVELOPER
        [Detailed feedback on what needs to be fixed, especially configuration issues]
        
        ## APPROVAL DECISION
        [Explain why you approved or rejected, focusing on whether the code is production-ready]
        """
        
        review_text = self.llm.generate_text(prompt)
        
        # Parse review to extract approval status and issues
        approved = "REVIEW STATUS: APPROVED" in review_text
        
        # Extract critical issues
        critical_issues = []
        if "## CRITICAL ISSUES" in review_text:
            issues_section = review_text.split("## CRITICAL ISSUES")[1].split("##")[0]
            for line in issues_section.split("\n"):
                if line.strip().startswith(("1.", "2.", "3.", "4.", "5.", "6.", "7.", "8.", "9.")):
                    critical_issues.append(line.strip())
        
        # Extract feedback
        feedback = review_text
        if "## FEEDBACK FOR DEVELOPER" in review_text:
            feedback = review_text.split("## FEEDBACK FOR DEVELOPER")[1].split("##")[0].strip()
        
        return {
            "approved": approved,
            "critical_issues": critical_issues,
            "full_review": review_text,
            "feedback": feedback
        }
