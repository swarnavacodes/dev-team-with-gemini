from agents.base_agent import BaseAgent

class DeveloperAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="Emily", role="Software Developer")

    def perform_task(self, task: str, context: str = "") -> str:
        prompt = self._build_prompt(
            task=f"Write production-quality code for: {task}",
            context=context
        )
        prompt += """
        As a Software Developer, write complete, production-ready code based on the technical plan provided.
        
        CRITICAL FORMATTING RULES:
        1. You MUST use this exact format for EVERY file:
        
        ### path/to/filename.ext
        ```language
        code content here
        ```
        
        2. MANDATORY FILES CHECKLIST - You MUST include ALL of these:
           
           ✅ SOURCE CODE:
           - All application source files (components, models, routes, etc.)
           
           ✅ CONFIGURATION FILES (CRITICAL - DO NOT SKIP):
           - package.json for BOTH client AND server
           - docker-compose.yml (for MongoDB or any database)
           - .env.example (environment variables template)
           - server/.env (with DATABASE_URL, PORT, etc.)
           
           ✅ FRONTEND SPECIFIC (if React/Vue/Angular):
           - public/index.html (REQUIRED for React apps)
           - All CSS files for components
           
           ✅ DOCUMENTATION:
           - README.md with setup instructions
           - Include how to run with Docker
        
        3. Code Quality Requirements:
           - Source code files
           - Configuration files (package.json, .env.example, etc.)
           - Docker files (docker-compose.yml, Dockerfile if needed)
           - README.md with setup instructions
           - public/index.html for React apps
        
        3. Code Quality Requirements:
           - Add proper error handling (try-catch blocks)
           - Include input validation
           - Add helpful comments for complex logic
           - Use consistent naming conventions
           - Follow best practices for the language/framework
        
        4. Configuration Files:
           - Create .env.example with all required environment variables
           - Include docker-compose.yml for any databases or services
           - Add comprehensive README.md with:
             * Prerequisites
             * Installation steps
             * How to run
             * Environment variables
             * Troubleshooting
        
        5. Frontend Specific:
           - Always include public/index.html
           - Add proper CSS styling (not just basic styles)
           - Include responsive design
           - Add loading states and error messages
        
        6. Backend Specific:
           - Proper middleware setup
           - CORS configuration
           - Environment variable validation
           - Database connection error handling
        
        Example format:
        
        ### client/public/index.html
        ```html
        <!DOCTYPE html>
        <html lang="en">
          <head>
            <meta charset="utf-8" />
            <title>App Title</title>
          </head>
          <body>
            <div id="root"></div>
          </body>
        </html>
        ```
        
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
        
        Now generate ALL the code files following this format exactly.
        """
        
        return self.llm.generate_text(prompt)
