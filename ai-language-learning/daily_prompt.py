import json
from datetime import date
from pathlib import Path

from email_client import EMAIL_ADDRESS, send_email
from QBank import QBank
from workout import todays_workout

BASE_DIR = Path(__file__).parent
PENDING_PATH = BASE_DIR / "pending.json"

TYPE_LABELS = {
    "translate_to_spanish": "Translate to Spanish",
    "translate_to_english": "Translate to English",
    "open_question": "Answer in Spanish",
    "fill_in_blank": "Fill in the blank",
}


def build_body(prompt):
    label = TYPE_LABELS.get(prompt["type"], prompt["type"])
    return (
        f"Today's Spanish practice ({label}):\n\n"
        f"    {prompt['prompt']}\n\n"
        "Reply directly to this email with your answer and it'll be graded "
        "automatically.\n\n"
        "---\n\n"
        f"Today's workout:\n\n{todays_workout()}"
    )


def main():
    if PENDING_PATH.exists():
        print(
            "A prompt is already pending a reply (see pending.json). "
            "Skipping send so answers don't get mixed up."
        )
        return

    bank = QBank()
    prompt = bank.next_prompt()
    today = date.today().isoformat()
    subject = f"Spanish Practice #{prompt['id']} - {today}"

    message_id = send_email(EMAIL_ADDRESS, subject, build_body(prompt))

    with open(PENDING_PATH, "w") as f:
        json.dump(
            {
                "message_id": message_id,
                "date_sent": today,
                "prompt": prompt,
            },
            f,
            indent=2,
        )

    print(f"Sent prompt #{prompt['id']} ({prompt['type']}) and saved pending state.")


if __name__ == "__main__":
    main()
