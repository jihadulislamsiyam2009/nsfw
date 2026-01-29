import os
from openai import OpenAI
import google.generativeai as genai

class AIService:
    def __init__(self):
        self.openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY", "sk-placeholder"))
        genai.configure(api_key=os.getenv("GEMINI_API_KEY", "placeholder"))
        self.gemini_model = genai.GenerativeModel('gemini-pro')

    async def get_openai_completion(self, prompt: str, system_prompt: str = "You are a helpful coding assistant.") -> str:
        try:
            response = self.openai_client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": prompt}
                ]
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error from OpenAI: {str(e)}"

    async def get_gemini_completion(self, prompt: str) -> str:
        try:
            response = self.gemini_model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Error from Gemini: {str(e)}"

    async def generate_code(self, description: str, language: str) -> str:
        prompt = f"Generate {language} code for the following description: {description}. Provide only the code, no explanation."
        return await self.get_openai_completion(prompt)

    async def explain_code(self, code: str) -> str:
        prompt = f"Explain the following code:\n\n{code}"
        return await self.get_openai_completion(prompt)

    async def fix_bugs(self, code: str, error: str = "") -> str:
        prompt = f"Fix the bugs in this code:\n\n{code}\n\nError message: {error}. Provide only the fixed code."
        return await self.get_openai_completion(prompt)
