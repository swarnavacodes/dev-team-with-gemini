import os
import re

class FileManager:
    @staticmethod
    def create_project_folder(task_name: str) -> str:
        """Creates a project folder based on the task name."""
        # Sanitize task name
        safe_name = re.sub(r'[^a-zA-Z0-9]', '_', task_name).lower()
        # Truncate if too long
        safe_name = safe_name[:50]
        
        # Add timestamp or unique identifier if needed, but for now simple is fine
        # Ensure unique name
        base_path = safe_name
        counter = 1
        while os.path.exists(base_path):
            base_path = f"{safe_name}_{counter}"
            counter += 1
            
        os.makedirs(base_path)
        return base_path

    @staticmethod
    def save_text_file(folder: str, filename: str, content: str):
        """Saves text content to a file."""
        path = os.path.join(folder, filename)
        # Ensure parent directory exists
        os.makedirs(os.path.dirname(path) if os.path.dirname(path) else folder, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
    
    @staticmethod
    def create_project_structure(base_folder: str):
        """Creates organized project structure with docs/, src/, tests/ folders"""
        folders = [
            os.path.join(base_folder, "docs"),
            os.path.join(base_folder, "src"),
            os.path.join(base_folder, "tests")
        ]
        for folder in folders:
            os.makedirs(folder, exist_ok=True)
        return folders

    @staticmethod
    def parse_and_save_code(folder: str, llm_output: str):
        """Parses LLM output for code blocks and saves them to files."""
        # Regex to find ### filename.ext followed by a code block
        # Pattern explanation:
        # ###\s+([\w\.\-\/\\]+)  -> Matches ### filename.ext (with paths)
        # \s*                    -> Optional whitespace
        # ```\w*                 -> Start of code block (optional language)
        # \s*                    -> Optional whitespace
        # (.*?)                  -> The code content (non-greedy)
        # ```                    -> End of code block
        
        pattern = r"###\s+([\w\.\-\/\\]+)\s*```[\w]*\s*(.*?)```"
        matches = re.findall(pattern, llm_output, re.DOTALL)
        
        if not matches:
            print("Warning: No code blocks found in the expected format.")
            return
        
        for filename, code in matches:
            # Clean up code
            code = code.strip()
            path = os.path.join(folder, filename)
            
            # Ensure subdirectories exist if filename contains paths
            dir_path = os.path.dirname(path)
            if dir_path:
                os.makedirs(dir_path, exist_ok=True)
            
            with open(path, "w", encoding="utf-8") as f:
                f.write(code)
            print(f"✓ Saved file: {filename}")
