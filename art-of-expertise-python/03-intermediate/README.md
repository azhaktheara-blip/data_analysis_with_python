# Intermediate Python

Build a command-line practice log. It records what you studied and how many minutes you spent. When you close the program, the entries stay in a JSON file.

## Try the finished program

Run these commands from the `art-of-expertise-python` course folder. The first `add` command creates `practice.json` inside `03-intermediate`. Use `--file other.json` before the command name if you want a separate log.

```sh
cd 03-intermediate
python solution/cli.py add "Python functions" 25
python solution/cli.py add "Working with files" 35
python solution/cli.py list
python solution/cli.py total
```

On a fresh log, `list` prints both entries and `total` prints `Total: 60 minutes`. Run `python solution/cli.py --help` to see the options.

## 1. Represent an entry with a dataclass

A module is a Python file you can import. `cli.py` reads command-line arguments, and `practice_log.py` handles the records. Keeping those jobs in separate modules lets your tests use the record-handling code without running the command-line program.

Read `PracticeEntry` in [starter/practice_log.py](starter/practice_log.py). The `@dataclass` decorator creates an initializer so you can write `PracticeEntry("Loops", 20)`. Python calls `__post_init__` immediately after initialization. Add validation there so a topic must be a string with at least one non-whitespace character and minutes must be a positive integer.

## 2. Save and load JSON

Implement `load_entries` and `save_entries` in the starter. A `pathlib.Path` can read a file with `read_text(encoding="utf-8")` and write it with `write_text(text, encoding="utf-8")`. Use `json.loads` to read JSON and `json.dumps` to write it. `dataclasses.asdict` converts an entry into a dictionary that JSON can store.

- If reading raises `FileNotFoundError`, return `[]`. A new log has zero entries.
- Require a JSON list whose items are objects with `topic` and `minutes`. Turn each object into a `PracticeEntry` so stored entries go through the same validation as new ones.
- Raise `ValueError` for malformed records. Let the CLI report invalid JSON or problems reading the file so the learner can see what went wrong.

The solution writes to a temporary file before replacing the saved log. This protects the previous data if writing the new file fails. Try the simpler `Path.write_text` version first, then read the solution to see how `Path.replace` works.

## 3. Connect the CLI

The argument parser is ready in [starter/cli.py](starter/cli.py). Complete `run_command` and `total_minutes`.

- `add` loads the log, appends a valid entry, and saves the updated list.
- `list` prints each topic and its minutes in the order the entries were added.
- `total` prints the sum of the minutes. The total of an empty log is zero.

Try your version with a path you can use for practice. Run the commands from the `03-intermediate` folder.

```sh
python starter/cli.py --file starter/practice.json add "Writing modules" 20
python starter/cli.py --file starter/practice.json list
python starter/cli.py --file starter/practice.json total
python starter/cli.py --file starter/practice.json add "Writing modules" 0
```

The last command should print an error and leave the saved entries intact. `main()` catches expected file and validation errors. The `if __name__ == "__main__"` guard lets Python run `main()` for a direct command and skips it when another file imports the module.

## 4. Test it

From `03-intermediate`, run the reference tests with `unittest`.

```sh
python -m unittest -v
```

[test_practice_log.py](test_practice_log.py) covers a missing log, a save-and-load round trip, invalid input, and totals. To run the same tests against your work, change its import from `solution.practice_log` to `starter.practice_log`. Add one test for an empty total or an invalid topic stored in an otherwise valid JSON file.
