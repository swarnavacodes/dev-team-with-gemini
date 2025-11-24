import os
import subprocess
import time
from agents.base_agent import BaseAgent

class QEAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="Alex", role="Quality Engineer")

    def perform_task(self, task: str, context: str = "") -> str:
        prompt = self._build_prompt(
            task=f"Perform comprehensive quality analysis for: {task}",
            context=context
        )
        prompt += """
        As a Quality Engineer, perform a thorough quality analysis of the code and design.
        
        # Quality Engineering Report
        
        ## 1. Code Review
        
        ### Strengths
        - List what was done well
        - Good practices observed
        
        ### Issues Found
        
        #### Critical Issues (Must Fix)
        - **Issue 1:** Description
          - **Location:** File and line/component
          - **Impact:** What could go wrong
          - **Recommendation:** How to fix
        
        #### Medium Issues (Should Fix)
        - Similar format
        
        #### Low Issues (Nice to Have)
        - Similar format
        
        ## 2. Functional Testing Plan
        
        ### Test Case 1: [Feature Name]
        **Objective:** What we're testing
        **Steps:**
        1. Step 1
        2. Step 2
        **Expected Result:** What should happen
        **Test Data:** Sample data to use
        
        ## 3. UI/UX Review
        
        ### Usability
        - Is the UI intuitive?
        - Are error messages helpful?
        - Is loading state handled?
        
        ### Accessibility
        - Keyboard navigation
        - Screen reader support
        - Color contrast
        
        ### Responsiveness
        - Mobile compatibility
        - Tablet compatibility
        - Desktop experience
        
        ## 4. Security Review
        - Input validation present?
        - SQL injection prevention?
        - XSS protection?
        - Authentication/Authorization proper?
        - Sensitive data handling?
        
        ## 5. Performance Considerations
        - Database query optimization
        - API response times
        - Frontend bundle size
        - Caching strategy
        
        ## 6. Error Handling Review
        - Are errors caught properly?
        - Are error messages user-friendly?
        - Is logging implemented?
        
        ## 7. Test Coverage Analysis
        - What's covered by tests?
        - What's missing test coverage?
        - Recommended additional tests
        
        ## 8. Deployment Readiness
        - [ ] All configuration files present
        - [ ] Environment variables documented
        - [ ] README complete
        - [ ] Docker setup working
        - [ ] Dependencies listed
        
        ## 9. Recommendations
        
        ### High Priority
        1. Recommendation 1
        2. Recommendation 2
        
        ### Medium Priority
        1. Recommendation 1
        
        ### Low Priority
        1. Recommendation 1
        
        ## 10. Overall Assessment
        **Quality Score:** X/10
        **Ready for Production:** Yes/No (with conditions)
        **Summary:** Brief overall assessment
        """
        
        return self.llm.generate_text(prompt)
    
    def run_automated_tests(self, project_path: str) -> dict:
        """
        Run automated tests on the generated project
        Returns: dict with test results
        """
        results = {
            "docker_check": False,
            "dependencies_check": False,
            "server_start": False,
            "client_start": False,
            "api_health": False,
            "errors": []
        }
        
        try:
            # Check if Docker is running
            docker_check = subprocess.run(
                ["docker", "ps"],
                capture_output=True,
                text=True,
                timeout=5
            )
            results["docker_check"] = docker_check.returncode == 0
            
            # Check if package.json exists
            server_pkg = os.path.join(project_path, "src", "server", "package.json")
            client_pkg = os.path.join(project_path, "src", "client", "package.json")
            
            results["dependencies_check"] = os.path.exists(server_pkg) and os.path.exists(client_pkg)
            
        except Exception as e:
            results["errors"].append(f"Automated test error: {str(e)}")
        
        return results
    
    def validate_required_files(self, project_path: str) -> dict:
        """
        Validate that all required files are present
        Returns: dict with validation results
        """
        required_files = {
            "docker-compose.yml": os.path.join(project_path, "src", "docker-compose.yml"),
            "server/.env": os.path.join(project_path, "src", "server", ".env"),
            "server/package.json": os.path.join(project_path, "src", "server", "package.json"),
            "client/package.json": os.path.join(project_path, "src", "client", "package.json"),
            "client/public/index.html": os.path.join(project_path, "src", "client", "public", "index.html"),
            "README.md": os.path.join(project_path, "src", "README.md"),
        }
        
        results = {
            "missing_files": [],
            "present_files": [],
            "all_present": True
        }
        
        for file_name, file_path in required_files.items():
            # Check multiple possible locations (handle different project structures)
            possible_paths = [
                file_path,
                file_path.replace("src/", "src/*/"),  # Any subdirectory
            ]
            
            # Also check if file exists anywhere in src directory
            src_dir = os.path.join(project_path, "src")
            if os.path.exists(src_dir):
                for root, dirs, files in os.walk(src_dir):
                    if os.path.basename(file_path) in files:
                        full_path = os.path.join(root, os.path.basename(file_path))
                        possible_paths.append(full_path)
            
            found = False
            for path in possible_paths:
                if os.path.exists(path):
                    results["present_files"].append(file_name)
                    found = True
                    break
            
            if not found:
                results["missing_files"].append(file_name)
                results["all_present"] = False
        
        return results
    
    def generate_test_script(self, project_path: str) -> str:
        """
        Generate a test script that can be run manually
        """
        script = """#!/bin/bash
# Automated Test Script for Generated Application

echo "========================================="
echo "Starting Automated Tests"
echo "========================================="

# Test 1: Check Docker
echo "\\n[1/5] Checking Docker..."
if docker ps > /dev/null 2>&1; then
    echo "✓ Docker is running"
else
    echo "✗ Docker is not running. Please start Docker Desktop."
    exit 1
fi

# Test 2: Start MongoDB
echo "\\n[2/5] Starting MongoDB..."
cd "$(dirname "$0")"
if [ -f "docker-compose.yml" ]; then
    docker-compose up -d
    echo "✓ MongoDB started"
else
    echo "✗ docker-compose.yml not found"
    exit 1
fi

# Test 3: Install Server Dependencies
echo "\\n[3/5] Installing server dependencies..."
cd src/server
npm install
if [ $? -eq 0 ]; then
    echo "✓ Server dependencies installed"
else
    echo "✗ Failed to install server dependencies"
    exit 1
fi

# Test 4: Install Client Dependencies
echo "\\n[4/5] Installing client dependencies..."
cd ../client
npm install
if [ $? -eq 0 ]; then
    echo "✓ Client dependencies installed"
else
    echo "✗ Failed to install client dependencies"
    exit 1
fi

# Test 5: Check for required files
echo "\\n[5/5] Checking for required files..."
REQUIRED_FILES=(
    "../server/app.js"
    "../server/package.json"
    "package.json"
    "public/index.html"
)

ALL_PRESENT=true
for file in "${REQUIRED_FILES[@]}"; do
    if [ -f "$file" ]; then
        echo "✓ $file exists"
    else
        echo "✗ $file is missing"
        ALL_PRESENT=false
    fi
done

echo "\\n========================================="
if [ "$ALL_PRESENT" = true ]; then
    echo "✓ All tests passed!"
    echo "========================================="
    echo "\\nTo start the application:"
    echo "1. Terminal 1: cd src/server && npm start"
    echo "2. Terminal 2: cd src/client && npm start"
    echo "3. Open http://localhost:3000"
else
    echo "✗ Some tests failed"
    echo "========================================="
    exit 1
fi
"""
        return script
