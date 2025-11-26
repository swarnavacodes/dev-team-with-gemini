import yaml
import os
from pathlib import Path
from typing import Dict, Optional

class KnowledgeBase:
    """
    Knowledge base for tech stacks, role guidelines, and patterns.
    Loads YAML definitions and provides them to agents.
    """
    
    def __init__(self, base_path: str = "knowledge_base"):
        self.base_path = Path(base_path)
        self.tech_stacks: Dict[str, dict] = {}
        self.role_guidelines: Dict[str, dict] = {}
        self.patterns: Dict[str, dict] = {}
        self.loaded = False
    
    def load_all(self):
        """Load all knowledge base files"""
        if self.loaded:
            return
        
        self._load_tech_stacks()
        self._load_role_guidelines()
        self._load_patterns()
        self.loaded = True
        
        print(f"✓ Knowledge Base loaded:")
        print(f"  - {len(self.tech_stacks)} tech stacks")
        print(f"  - {len(self.role_guidelines)} role guidelines")
        print(f"  - {len(self.patterns)} patterns")
    
    def _load_tech_stacks(self):
        """Load tech stack definitions"""
        tech_stacks_dir = self.base_path / "tech_stacks"
        if not tech_stacks_dir.exists():
            return
        
        for file_path in tech_stacks_dir.glob("*.yaml"):
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    stack = yaml.safe_load(f)
                    if stack and 'name' in stack:
                        self.tech_stacks[stack['name']] = stack
            except Exception as e:
                print(f"Warning: Failed to load {file_path}: {e}")
    
    def _load_role_guidelines(self):
        """Load role-specific guidelines"""
        guidelines_dir = self.base_path / "role_guidelines"
        if not guidelines_dir.exists():
            return
        
        for file_path in guidelines_dir.glob("*.yaml"):
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    guideline = yaml.safe_load(f)
                    if guideline and 'role' in guideline:
                        self.role_guidelines[guideline['role']] = guideline
            except Exception as e:
                print(f"Warning: Failed to load {file_path}: {e}")
    
    def _load_patterns(self):
        """Load common patterns"""
        patterns_dir = self.base_path / "patterns"
        if not patterns_dir.exists():
            return
        
        for file_path in patterns_dir.glob("*.yaml"):
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    pattern = yaml.safe_load(f)
                    if pattern and 'name' in pattern:
                        self.patterns[pattern['name']] = pattern
            except Exception as e:
                print(f"Warning: Failed to load {file_path}: {e}")
    
    def get_tech_stack(self, name: str) -> Optional[dict]:
        """Get tech stack definition by name"""
        if not self.loaded:
            self.load_all()
        return self.tech_stacks.get(name)
    
    def get_role_guidelines(self, role: str, tech_stack: Optional[str] = None) -> Optional[dict]:
        """
        Get role guidelines, optionally with tech-stack-specific context
        """
        if not self.loaded:
            self.load_all()
        
        guidelines = self.role_guidelines.get(role)
        if not guidelines:
            return None
        
        # If tech stack specified, merge tech-stack-specific guidelines
        if tech_stack and 'tech_stack_specific' in guidelines:
            stack_specific = guidelines['tech_stack_specific'].get(tech_stack, {})
            if stack_specific:
                # Create a copy and add current stack guidelines
                guidelines = guidelines.copy()
                guidelines['current_stack_guidelines'] = stack_specific
        
        return guidelines
    
    def get_pattern(self, name: str) -> Optional[dict]:
        """Get pattern definition by name"""
        if not self.loaded:
            self.load_all()
        return self.patterns.get(name)
    
    def list_tech_stacks(self) -> list:
        """List all available tech stack names"""
        if not self.loaded:
            self.load_all()
        return list(self.tech_stacks.keys())
    
    def list_roles(self) -> list:
        """List all available role names"""
        if not self.loaded:
            self.load_all()
        return list(self.role_guidelines.keys())
