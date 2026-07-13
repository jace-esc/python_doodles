import json
import os

from google import genai
from google.genai import types

import env_config  # noqa: F401  (loads .env into os.environ)

MODEL = "gemini-2.5-flash"

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

GRADE_SCHEMA = types.Schema(
    type=types.Type.OBJECT,
    properties={
        "score": types.Schema(
            type=types.Type.INTEGER,
            description="Score from 0 to 10, where 10 is a fluent, correct answer.",
        ),
        "feedback": types.Schema(
            type=types.Type.STRING,
            description=(
                "Encouraging, specific feedback: what was right, what to "
                "correct (grammar/vocab/accents), and the corrected sentence "
                "if there were mistakes. 3-6 sentences, plain text."
            ),
        ),
    },
    required=["score", "feedback"],
)

SYSTEM_PROMPT = """You are a supportive but honest Spanish tutor grading a daily \
practice answer from a learner. Grade for correctness of grammar, vocabulary, \
and (when relevant) how well the translation captures the original meaning. \
Be encouraging but do not inflate the score. Respond only with the requested \
JSON."""


def grade_answer(prompt_type, prompt_text, answer_text):
    user_message = (
        f"Prompt type: {prompt_type}\n"
        f"Prompt given to the learner: {prompt_text}\n"
        f"Learner's answer: {answer_text}\n\n"
        "Grade this answer."
    )

    response = client.models.generate_content(
        model=MODEL,
        contents=user_message,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            response_mime_type="application/json",
            response_schema=GRADE_SCHEMA,
        ),
    )

    return json.loads(response.text)


if __name__ == "__main__":
    result = grade_answer(
        "translate_to_spanish", "How was your day?", "Como fue tu dia"
    )
    print(json.dumps(result, indent=2))
