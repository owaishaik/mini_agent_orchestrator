import os
import json
import google.genai as genai
from app.schema import Plan

class Planner:
    def __init__(self):
        self.client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
        # Using the updated model alias
        self.model = "gemini-2.5-flash" 

    async def create_plan(self, user_prompt: str) -> Plan:
        prompt = f"""
        You are an AI Task Planner. Convert the user request into a JSON object with a "tasks" field containing a list of steps.
        Tools: 
        1. cancel_order(order_id: str)
        2. send_email(email: str, message: str)

        User: "{user_prompt}"
        Output valid JSON only in format: {{"tasks": [{{"tool_name": "...", "arguments": {{...}}, "description": "..."}}]}}
        """
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
            config={"response_mime_type": "application/json"}
        )
        return Plan.model_validate_json(response.text)