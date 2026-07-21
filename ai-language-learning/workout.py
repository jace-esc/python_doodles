from datetime import date

ROUTINE = {
    "Sunday": {
        "type": "rest",
        "note": "Light walk, stretching, or mobility work.",
    },
    "Monday": {
        "type": "lift",
        "label": "Push",
        "exercises": [
            ("Shoulder Press", "10 lbs", 3, 10),
            ("Floor Press", "10 lbs", 3, 10),
            ("Lateral Raise", "10 lbs", 2, 10),
            ("Tricep Kickback", "10 lbs", 2, 10),
            ("Push-ups (or knee push-ups)", "bodyweight", 2, 8),
        ],
    },
    "Tuesday": {
        "type": "lift",
        "label": "Core & Mobility",
        "exercises": [
            ("Dead Bug", "bodyweight", 3, 8),
            ("Plank", "—", 2, "30 sec"),
            ("Russian Twist", "bodyweight", 3, 10),
            ("Glute Bridge", "10 lbs", 3, 10),
        ],
    },
    "Wednesday": {
        "type": "lift",
        "label": "Pull",
        "exercises": [
            ("Single Arm Row", "10 lbs", 3, 10),
            ("Bent Over Row", "10 lbs", 3, 10),
            ("Curl", "10 lbs", 2, 10),
            ("Hammer Curl", "10 lbs", 2, 10),
            ("Superman", "bodyweight", 3, 10),
        ],
    },
    "Thursday": {
        "type": "rest",
        "note": "Light walk, stretching, or mobility work.",
    },
    "Friday": {
        "type": "lift",
        "label": "Legs & Core",
        "exercises": [
            ("Goblet Squat", "10 lbs", 3, 10),
            ("Lunge", "10 lbs", 3, "8 (each leg)"),
            ("RDL (Romanian Deadlift)", "10 lbs", 3, 8),
            ("Glute Bridge", "10 lbs", 3, 10),
            ("Plank", "—", 2, "30 sec"),
        ],
    },
    "Saturday": {
        "type": "lift",
        "label": "Full Body (Push/Pull)",
        "exercises": [
            ("Floor Press", "10 lbs", 3, 10),
            ("Bent Over Row", "10 lbs", 3, 10),
            ("Lateral Raise", "10 lbs", 2, 10),
            ("Single Arm Row", "10 lbs", 3, 10),
            ("Goblet Squat", "10 lbs", 3, 10),
            ("Push-ups", "bodyweight", 2, 8),
        ],
    },
}


def todays_workout(today=None):
    """Return the formatted routine for the given date (defaults to today)."""
    today = today or date.today()
    day = ROUTINE[today.strftime("%A")]
    day_name = today.strftime("%A")

    if day["type"] == "rest":
        return f"{day_name} — Rest/Modified\n{day['note']}"

    lines = [f"{day_name} — {day['label']}"]
    for name, weight, sets, reps in day["exercises"]:
        lines.append(f"  - {name}: {weight}, {sets} sets x {reps} reps")
    return "\n".join(lines)


if __name__ == "__main__":
    print(todays_workout())
