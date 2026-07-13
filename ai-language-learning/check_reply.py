import json
from datetime import date
from pathlib import Path

from email_client import EMAIL_ADDRESS, find_reply, send_email
from grader import grade_answer

BASE_DIR = Path(__file__).parent
PENDING_PATH = BASE_DIR / "pending.json"
HISTORY_PATH = BASE_DIR / "history.jsonl"


def main():
    if not PENDING_PATH.exists():
        print("No prompt is currently pending a reply.")
        return

    with open(PENDING_PATH) as f:
        pending = json.load(f)

    reply = find_reply(pending["message_id"])
    if reply is None:
        print("No reply found yet.")
        return

    prompt = pending["prompt"]
    result = grade_answer(prompt["type"], prompt["prompt"], reply["body"])

    feedback_body = (
        f"Score: {result['score']}/10\n\n"
        f"{result['feedback']}\n\n"
        f"---\n"
        f"Prompt: {prompt['prompt']}\n"
        f"Your answer: {reply['body']}"
    )
    send_email(
        EMAIL_ADDRESS,
        f"Re: Spanish Practice #{prompt['id']} - Graded",
        feedback_body,
        in_reply_to=pending["message_id"],
    )

    with open(HISTORY_PATH, "a") as f:
        f.write(
            json.dumps(
                {
                    "date": date.today().isoformat(),
                    "prompt": prompt,
                    "answer": reply["body"],
                    "score": result["score"],
                    "feedback": result["feedback"],
                }
            )
            + "\n"
        )

    PENDING_PATH.unlink()
    print(f"Graded reply for prompt #{prompt['id']}: {result['score']}/10")


if __name__ == "__main__":
    main()
