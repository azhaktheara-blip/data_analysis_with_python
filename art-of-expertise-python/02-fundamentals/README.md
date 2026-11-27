# 02 · Python fundamentals

Build an Art of Expertise practice report that adds up minutes by skill and shows which skills still need attention. You’ll use functions, lists, tuples, dictionaries, sets, and a comprehension.

## Start here

Run the starter from the `art-of-expertise-python` course folder, then open it in your editor.

```text
python 02-fundamentals/starter.py
```

The starter prints headings and placeholder results. Implement one function at a time and rerun the script as you go.

## Practice

1. **Validate a session.** In `parse_session`, remove spaces from the ends of the skill name and convert it to lowercase. Convert `minutes_text` with `int()`. Return the pair `(skill, minutes)` if the skill has a name and the minutes are positive. Return `None` if any check fails.
2. **Add up minutes.** In `summarize_sessions`, loop over the list of session pairs and call `parse_session` for each pair. Add valid minutes to a dictionary keyed by skill. Return that dictionary along with the number of invalid rows.
3. **Find skills that meet the goal.** In `skills_at_goal`, use a list comprehension over `totals.items()` to collect the skills at or above the minute goal. Return the names in alphabetical order.
4. **Find missing skills.** In `missing_skills`, turn the dictionary keys into a set with `set(totals)`. Subtract it from the set of planned skills.

When converting user input, `int()` can raise `ValueError`. This pattern lets your function handle those rows and continue.

```python
try:
    minutes = int(minutes_text)
except ValueError:
    return None
```

If a skill is new, `totals.get(skill, 0)` gives you a starting value of zero.

## Check your result

With the supplied practice data, your report should print the following.

```text
Minutes by skill
  git: 20
  python: 75
  testing: 30
Skills with at least 30 minutes: python, testing
Planned skills with no valid session: documentation
Invalid rows skipped: 4
```

Then try these edits to the data and goal in `starter.py`.

- Add `(" GIT ", "10")` to the session list. Git should total 30 minutes and appear in the goal list.
- Add `("documentation", "15")`. Documentation should disappear from the missing skills list.
- Empty the session list. All planned skills should appear in the missing skills list, with zero invalid rows.

## Compare with the solution

```text
python 02-fundamentals/solution.py
```

Open [solution.py](solution.py) and compare the functions with yours. As a stretch exercise, accept the goal from the user with `input()` and reuse your validation approach before printing the report.
