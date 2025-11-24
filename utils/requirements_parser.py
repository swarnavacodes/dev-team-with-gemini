import os

class RequirementsParser:
    @staticmethod
    def parse_file(file_path: str) -> str:
        """Parse requirements markdown file and return content"""
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Requirements file not found: {file_path}")
        
        if not file_path.endswith('.md'):
            raise ValueError("Requirements file must be a markdown (.md) file")
        
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        if not content.strip():
            raise ValueError("Requirements file is empty")
        
        return content
    
    @staticmethod
    def extract_project_name(content: str) -> str:
        """Extract project name from requirements (first # heading)"""
        lines = content.split('\n')
        for line in lines:
            if line.startswith('# '):
                # Remove '# ' and 'Project:' prefix if present
                name = line[2:].strip()
                if name.lower().startswith('project:'):
                    name = name[8:].strip()
                return name
        return "unnamed-project"
