# Capstone practice log

Build a command-line program that records study sessions and reports how much time you spent on each topic. Create `04-advanced/capstone/` with `practice_log.py` and `test_practice_log.py`. Use `argparse`, `pathlib`, `json`, and `unittest` from the standard library.

## Build it in stages

1. Implement `add TOPIC MINUTES`. Strip surrounding spaces from the topic and validate that minutes is a positive integer. Append one JSON object per line containing `topic` and `minutes`. Use UTF-8 so users can enter topics in any language.
2. Implement `summary`. Read records one at a time with a generator and total the minutes for each topic. Print topics in alphabetical order followed by the overall total.
3. Add a required `--file PATH` option so users choose where to save their study log. Treat a missing file as an empty log when summarizing. If a saved record has invalid JSON or fields, print an error with its line number and exit with a nonzero status.
4. Write automated tests. Use `tempfile.TemporaryDirectory` so tests create fresh files and clean them up afterward.

## Verify your result

Run these from the `art-of-expertise-python` course folder with a fresh log. The directory for the log should already exist.

```powershell
python 04-advanced/capstone/practice_log.py --file 04-advanced/capstone/example.jsonl add loops 15
python 04-advanced/capstone/practice_log.py --file 04-advanced/capstone/example.jsonl add functions 25
python 04-advanced/capstone/practice_log.py --file 04-advanced/capstone/example.jsonl add loops 10
python 04-advanced/capstone/practice_log.py --file 04-advanced/capstone/example.jsonl summary
```

You should see this summary.

```text
functions: 25 minutes
loops: 25 minutes
Total: 50 minutes
```

Check that `add loops 0`, `add loops -5`, `add loops ten`, and `add " " 5` each fail with a clear error and leave the existing log intact. A summary of a missing file should print `Total: 0 minutes`. A malformed second line should produce an error that identifies line 2.

Run your tests and check that they cover storage, totals, invalid input, and malformed saved records.

```powershell
python -m unittest discover -s 04-advanced/capstone -v
```

Keep personal log data out of your commit. You can use sample data in tests to show how the program works.
