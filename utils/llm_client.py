import google.generativeai as genai
from config import MODEL_NAME, GENERATION_CONFIG

class LLMClient:
    def __init__(self):
        self.model = genai.GenerativeModel(
            model_name=MODEL_NAME,
            generation_config=GENERATION_CONFIG,
        )

    def generate_text(self, prompt: str) -> str:
        """Generates text from the LLM based on the prompt."""
        try:
            chat_session = self.model.start_chat(history=[])
            response = chat_session.send_message(prompt)
            return response.text
        except Exception as e:
            print(f"Error generating text: {e}")
            return ""
