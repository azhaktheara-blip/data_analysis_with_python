"""Complete the four functions to generate a practice report."""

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
    # TODO: Normalize the name, convert the minutes, and validate both.
    return None


def summarize_sessions(rows):
    """Return the minutes per skill and the number of invalid rows."""
    # TODO: Call parse_session for each row and accumulate valid minutes.
    return {}, 0


def skills_at_goal(totals, goal):
    """Return an alphabetized list of skills that reached the goal."""
    # TODO: Filter totals.items() with a list comprehension and sort the names.
    return []


def missing_skills(planned_skills, totals):
    """Return the set of planned skills with zero valid sessions."""
    # TODO: Subtract the skill names in totals from planned_skills.
    return set()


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
