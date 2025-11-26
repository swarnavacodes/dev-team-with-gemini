import subprocess
import os
import json
from typing import Dict, List
from agents.base_agent import BaseAgent

class CompilationValidator(BaseAgent):
    """
    Validates that generated code actually compiles and runs.
    Catches syntax errors, missing dependencies, and build issues.
    """
    
    def __init__(self):
        super().__init__(name="CompilationValidator", role="Build Validator")
        self.timeout_install = 300  # 5 minutes for npm install
        self.timeout_build = 180    # 3 minutes for build
        self.timeout_lint = 60      # 1 minute for linting
    
    def validate_project(self, project_path: str) -> Dict:
        """
        Run comprehensive compilation checks on generated project.
        
        Returns:
            Dict with validation results including:
            - valid: bool (overall pass/fail)
            - errors: List of critical errors
            - warnings: List of warnings
            - checks_run: List of checks performed
            - summary: Human-readable summary
        """
        print(f"  [CompilationValidator] Starting validation for {project_path}")
        
        results = {
            "valid": True,
            "errors": [],
            "warnings": [],
            "checks_run": [],
            "summary": ""
        }
        
        client_path = os.path.join(project_path, "src", "client")
        server_path = os.path.join(project_path, "src", "server")
        
        # Check 1: Validate package.json exists
        if not self._check_package_json(client_path):
            results["errors"].append({
                "check": "package.json validation",
                "location": "client",
                "error": "package.json not found or invalid"
            })
            results["valid"] = False
            return results
        
        if not self._check_package_json(server_path):
            results["errors"].append({
                "check": "package.json validation",
                "location": "server",
                "error": "package.json not found or invalid"
            })
            results["valid"] = False
            return results
        
        # Check 2: npm install (client)
        print(f"  [CompilationValidator] Running npm install (client)...")
        client_install = self._run_npm_install(client_path, "client")
        results["checks_run"].append("npm install (client)")
        
        if not client_install["success"]:
            results["valid"] = False
            results["errors"].append({
                "check": "npm install",
                "location": "client",
                "error": client_install["error"]
            })
        else:
            print(f"  ✅ Client dependencies installed")
        
        # Check 3: npm install (server)
        print(f"  [CompilationValidator] Running npm install (server)...")
        server_install = self._run_npm_install(server_path, "server")
        results["checks_run"].append("npm install (server)")
        
        if not server_install["success"]:
            results["valid"] = False
            results["errors"].append({
                "check": "npm install",
                "location": "server",
                "error": server_install["error"]
            })
        else:
            print(f"  ✅ Server dependencies installed")
        
        # Check 4: ESLint (client) - only if install succeeded
        if client_install["success"]:
            print(f"  [CompilationValidator] Running ESLint (client)...")
            lint_result = self._run_eslint(client_path)
            results["checks_run"].append("ESLint (client)")
            
            if lint_result["errors"]:
                # Lint errors are warnings, not critical
                results["warnings"].extend(lint_result["errors"])
                print(f"  ⚠️  Found {len(lint_result['errors'])} lint warning(s)")
        
        # Check 5: Build attempt (client) - only if install succeeded
        if client_install["success"]:
            print(f"  [CompilationValidator] Running build (client)...")
            build_result = self._run_build(client_path)
            results["checks_run"].append("npm run build (client)")
            
            if not build_result["success"]:
                results["valid"] = False
                results["errors"].append({
                    "check": "build",
                    "location": "client",
                    "error": build_result["error"]
                })
            else:
                print(f"  ✅ Client build successful")
        
        # Generate summary
        results["summary"] = self._generate_summary(results)
        
        return results
    
    def _check_package_json(self, path: str) -> bool:
        """Check if package.json exists and is valid JSON"""
        package_json_path = os.path.join(path, "package.json")
        
        if not os.path.exists(package_json_path):
            return False
        
        try:
            with open(package_json_path, 'r') as f:
                json.load(f)
            return True
        except json.JSONDecodeError:
            return False
    
    def _run_npm_install(self, path: str, location: str) -> Dict:
        """Run npm install and capture output"""
        if not os.path.exists(path):
            return {
                "success": False,
                "error": f"Directory not found: {path}"
            }
        
        try:
            result = subprocess.run(
                ["npm", "install"],
                cwd=path,
                capture_output=True,
                text=True,
                timeout=self.timeout_install
            )
            
            if result.returncode == 0:
                return {"success": True, "error": None}
            else:
                # Extract meaningful error from stderr
                error_msg = self._extract_npm_error(result.stderr)
                return {"success": False, "error": error_msg}
                
        except subprocess.TimeoutExpired:
            return {
                "success": False,
                "error": f"npm install timed out after {self.timeout_install}s"
            }
        except FileNotFoundError:
            return {
                "success": False,
                "error": "npm not found. Please install Node.js"
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def _run_eslint(self, path: str) -> Dict:
        """Run ESLint and capture errors (non-critical)"""
        try:
            # Check if eslint is available
            result = subprocess.run(
                ["npx", "eslint", "src/", "--format=json", "--max-warnings=10"],
                cwd=path,
                capture_output=True,
                text=True,
                timeout=self.timeout_lint
            )
            
            # Parse JSON output
            if result.stdout:
                try:
                    lint_results = json.loads(result.stdout)
                    errors = []
                    for file_result in lint_results:
                        if file_result.get("messages"):
                            for msg in file_result["messages"][:3]:  # Limit to 3 per file
                                errors.append({
                                    "file": file_result["filePath"],
                                    "line": msg.get("line"),
                                    "message": msg.get("message"),
                                    "severity": msg.get("severity")
                                })
                    return {"errors": errors}
                except json.JSONDecodeError:
                    return {"errors": []}
            
            return {"errors": []}
            
        except subprocess.TimeoutExpired:
            return {"errors": [{"message": "ESLint timed out"}]}
        except:
            # ESLint not available or failed - not critical
            return {"errors": []}
    
    def _run_build(self, path: str) -> Dict:
        """Attempt to build the project"""
        try:
            result = subprocess.run(
                ["npm", "run", "build"],
                cwd=path,
                capture_output=True,
                text=True,
                timeout=self.timeout_build
            )
            
            if result.returncode == 0:
                return {"success": True, "error": None}
            else:
                # Extract meaningful error
                error_msg = self._extract_build_error(result.stderr + result.stdout)
                return {"success": False, "error": error_msg}
                
        except subprocess.TimeoutExpired:
            return {
                "success": False,
                "error": f"Build timed out after {self.timeout_build}s"
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def _extract_npm_error(self, stderr: str) -> str:
        """Extract meaningful error message from npm stderr"""
        if not stderr:
            return "Unknown npm error"
        
        # Look for common error patterns
        lines = stderr.split('\n')
        
        # Find lines with "ERR!" or "error"
        error_lines = [line for line in lines if 'ERR!' in line or 'error' in line.lower()]
        
        if error_lines:
            # Return first few error lines
            return '\n'.join(error_lines[:5])
        
        # Return last 500 chars of stderr
        return stderr[-500:] if len(stderr) > 500 else stderr
    
    def _extract_build_error(self, output: str) -> str:
        """Extract meaningful error from build output"""
        if not output:
            return "Build failed with no output"
        
        lines = output.split('\n')
        
        # Look for compilation errors
        error_lines = []
        for i, line in enumerate(lines):
            if any(keyword in line.lower() for keyword in ['error', 'failed', 'cannot find', 'module not found']):
                # Include context (line before and after)
                start = max(0, i-1)
                end = min(len(lines), i+2)
                error_lines.extend(lines[start:end])
                
                if len(error_lines) > 20:  # Limit output
                    break
        
        if error_lines:
            return '\n'.join(error_lines)
        
        # Return last 1000 chars
        return output[-1000:] if len(output) > 1000 else output
    
    def _generate_summary(self, results: Dict) -> str:
        """Generate human-readable summary"""
        if results["valid"]:
            return f"✅ All compilation checks passed ({len(results['checks_run'])} checks)"
        else:
            error_count = len(results["errors"])
            warning_count = len(results["warnings"])
            return f"❌ Compilation failed: {error_count} error(s), {warning_count} warning(s)"
    
    def format_feedback_for_developer(self, results: Dict) -> str:
        """
        Format validation results as feedback for Developer agent.
        Returns structured feedback string.
        """
        if results["valid"]:
            return "✅ COMPILATION VALIDATION PASSED\nAll checks completed successfully."
        
        feedback = "🔴 COMPILATION VALIDATION FAILED\n\n"
        feedback += "The following issues must be fixed:\n\n"
        
        for i, error in enumerate(results["errors"], 1):
            feedback += f"{i}. **{error['check']}** ({error['location']})\n"
            feedback += f"   Error: {error['error'][:300]}\n"
            feedback += f"   Fix: Check {error['location']} for missing dependencies or syntax errors\n\n"
        
        if results["warnings"]:
            feedback += f"\n⚠️  Also found {len(results['warnings'])} linting warnings (non-critical)\n"
        
        return feedback
