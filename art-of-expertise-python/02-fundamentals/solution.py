"""Generate a report from a list of Art of Expertise practice sessions."""

SESSIONS = [
    (" Python ", "45"),
    ("git", "20"),
    ("PYTHON", "30"),
    ("testing", "30"),
    ("", "15"),
    ("documentation", "ten"),
    ("git", "0"),
    ("python", "-5"),
]
PLANNED_SKILLS = {"documentation", "git", "python", "testing"}


def parse_session(skill, minutes_text):
    """Return a normalized (skill, minutes) pair or None for an invalid row."""
    skill = skill.strip().lower()
    try:
        minutes = int(minutes_text)
    except ValueError:
        return None

    if not skill or minutes <= 0:
        return None
    return skill, minutes


def summarize_sessions(rows):
    """Return the minutes per skill and the number of invalid rows."""
    totals = {}
    skipped = 0
    for skill, minutes_text in rows:
        session = parse_session(skill, minutes_text)
        if session is None:
            skipped += 1
            continue

        skill, minutes = session
        totals[skill] = totals.get(skill, 0) + minutes

    return totals, skipped


def skills_at_goal(totals, goal):
    """Return an alphabetized list of skills that reached the goal."""
    reached_goal = [skill for skill, minutes in totals.items() if minutes >= goal]
    return sorted(reached_goal)


def missing_skills(planned_skills, totals):
    """Return the set of planned skills with zero valid sessions."""
    return planned_skills - set(totals)


def main():
    goal = 30
    totals, skipped = summarize_sessions(SESSIONS)
    reached_goal = skills_at_goal(totals, goal)
    missing = missing_skills(PLANNED_SKILLS, totals)

    print("Minutes by skill")
    for skill in sorted(totals):
        print(f"  {skill}: {totals[skill]}")
    print(f"Skills with at least {goal} minutes: {', '.join(reached_goal) or 'none'}")
    print(f"Planned skills with no valid session: {', '.join(sorted(missing)) or 'none'}")
    print(f"Invalid rows skipped: {skipped}")


if __name__ == "__main__":
    main()
