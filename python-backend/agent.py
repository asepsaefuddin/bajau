import google.generativeai as genai
import json
import os
from dotenv import load_dotenv
from mcp_server import MCPServer

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")


class UIAgent:

    def __init__(self):
        self.mcp = MCPServer()

    def run(self, query):

        elements = self.mcp.read_ui_file("login.json")

        prompt = f"""
You are a STRICT AI UI Agent.

Your job is ONLY to analyze UI elements from the provided UI JSON.

User request:
{query}

UI JSON:
{json.dumps(elements)}

You are ONLY allowed to perform these tasks:

1. Find UI element from the JSON
2. Generate UI workflow steps (ALWAYS 7 steps)
3. Generate UI component

If the user request is NOT related to the UI, UI interaction, or UI components,
you MUST return:

{{
 "status": "invalid_query",
 "message": "Query is not related to the UI"
}}

---

### TASK 1 — Find UI Element

Example query:
Find login button

Return:
{{
 "element_found": true,
 "element": {{}}
}}

If the element does not exist:

{{
 "element_found": false,
 "message": "Element not found in UI"
}}

---

### TASK 2 — Generate Procedural Workflow

Example query:
How do I reset my password?

IMPORTANT RULES:
- You MUST generate EXACTLY 7 steps
- Always return 7 steps even if the feature does not exist
- If the UI does not support the feature, explain the reasoning in 7 steps

Return format:

{{
 "task": "...",
 "steps": [
  "Step 1 ...",
  "Step 2 ...",
  "Step 3 ...",
  "Step 4 ...",
  "Step 5 ...",
  "Step 6 ...",
  "Step 7 ..."
 ]
}}

---

### TASK 3 — Generate UI Component

Example query:
Create a login button

Return:

{{
 "component":"button",
 "props":{{
   "text":"Login",
   "type":"submit"
 }}
}}

---

### IMPORTANT RULES

- ONLY answer questions related to the UI JSON
- NEVER answer general knowledge questions
- If the query is unrelated to UI → return invalid_query
- Always return VALID JSON
- Never use markdown
"""

        response = model.generate_content(prompt)

        text = response.text.replace("```json", "").replace("```", "").strip()

        try:
            result = json.loads(text)

            # Guarantee exactly 7 steps
            if "steps" in result:

                steps = result["steps"]

                if isinstance(steps, str):
                    steps = [steps]

                while len(steps) < 7:
                    steps.append(f"Step {len(steps)+1}: Additional reasoning based on UI.")

                result["steps"] = steps[:7]

            return result

        except Exception:

            return {
                "status": "error",
                "message": "Failed to parse model response",
                "raw": text
            }