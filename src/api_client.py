import os
import asyncio
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

class GeminiClient:
    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY")
        self.model_name = os.getenv("GEMINI_MODEL_NAME", "gemini-1.5-pro")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY not found in .env file")
        
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel(self.model_name)

    async def generate_section(self, prompt_text, book_content, user_context=""):
        """
        Sends a specific prompt-dimension analysis task to Gemini.
        """
        full_command = f"Context: {user_context}\n\nTask:\n{prompt_text}\n\nSource Material Provided Below:\n{book_content}"
        
        try:
            response = await self.model.generate_content_async(full_command)
            return response.text
        except Exception as e:
            return f"Error during generation: {str(e)}"

async def process_parallel(prompts_list, book_content, user_context=""):
    client = GeminiClient()
    tasks = []
    
    for filename, content in prompts_list:
        tasks.append(client.generate_section(content, book_content, user_context))
    
    # Execute all tasks concurrently
    results = await asyncio.gather(*tasks)
    return results
