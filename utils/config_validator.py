import os
import shutil
from pathlib import Path

class ConfigValidator:
    """
    Validates generated code against tech stack requirements
    and auto-fixes common configuration issues
    """
    
    def __init__(self, tech_stack, knowledge_base):
        self.tech_stack = tech_stack
        self.kb = knowledge_base
        self.templates_dir = Path("knowledge_base/templates")
    
    def validate_project(self, project_path):
        """Check if all required files exist and contain required content"""
        issues = []
        auto_fixable = []
        
        validation_rules = self.tech_stack.get('validation_rules', [])
        
        for rule in validation_rules:
            rule_issues = self._check_rule(rule, project_path)
            if rule_issues:
                issues.extend(rule_issues)
                if rule.get('auto_fix', False):
                    auto_fixable.extend(rule_issues)
        
        return {
            "valid": len(issues) == 0,
            "issues": issues,
            "auto_fixable": auto_fixable,
            "critical_count": sum(1 for i in issues if i.get('severity') == 'critical')
        }
    
    def _check_rule(self, rule, project_path):
        """Check a single validation rule"""
        issues = []
        rule_name = rule['name']
        severity = rule.get('severity', 'medium')
        
        for check in rule.get('checks', []):
            if 'file_exists' in check:
                file_path = os.path.join(project_path, check['file_exists'])
                if not os.path.exists(file_path):
                    issues.append({
                        "type": "missing_file",
                        "file": check['file_exists'],
                        "rule": rule_name,
                        "severity": severity,
                        "template": check.get('template')
                    })
            
            elif 'file_contains' in check:
                file_path = os.path.join(project_path, check['file_contains']['path'])
                if os.path.exists(file_path):
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                        required_text = check['file_contains']['text']
                        if required_text not in content:
                            issues.append({
                                "type": "missing_content",
                                "file": check['file_contains']['path'],
                                "missing": required_text,
                                "rule": rule_name,
                                "severity": severity,
                                "template": check.get('template')
                            })
        
        return issues
    
    def auto_fix_issues(self, project_path, issues):
        """Auto-fix issues using templates"""
        fixed = []
        
        for issue in issues:
            if issue.get('template'):
                success = self._apply_template(
                    project_path,
                    issue['file'],
                    issue['template']
                )
                if success:
                    fixed.append(issue['file'])
        
        return fixed
    
    def _apply_template(self, project_path, target_file, template_name):
        """Copy template file to target location"""
        try:
            template_path = self.templates_dir / template_name
            target_path = Path(project_path) / target_file
            
            # Create parent directories if needed
            target_path.parent.mkdir(parents=True, exist_ok=True)
            
            # Copy template
            if template_path.exists():
                shutil.copy(template_path, target_path)
                return True
            else:
                print(f"Warning: Template {template_name} not found")
                return False
        except Exception as e:
            print(f"Error applying template {template_name}: {e}")
            return False
    
    def get_critical_issues(self, validation_result):
        """Extract only critical issues"""
        return [i for i in validation_result['issues'] if i.get('severity') == 'critical']
