# 01 · Python basics

Use variables, input, arithmetic, conditions, and loops to write a simple practice tracker.

## Read and run the demo

From the course folder:

```powershell
python 01-basics/demo.py
```

Read the demo from top to bottom, then change `goal_minutes` from `50` to `100` and predict what the program will print. A variable gives a value a name. `if` chooses which lines run, and `for` repeats an indented block. An f-string, such as `f"Total: {total_minutes}"`, inserts the value inside the braces into a string.

## Build your three-day practice summary

Open [practice.py](practice.py). It already asks for your name and daily goal.

1. Display a greeting that includes the name.
2. Start a variable called `total_minutes` at `0`. Use `for day in range(1, 4):` to ask for minutes on three days and add each entry to the total. `input()` returns text, so use `int()` to turn each entry into a whole number.
3. Calculate the overall goal as the daily goal times three. Print the total and goal.
4. Print `Goal reached!` if the total is at least the goal. Otherwise, print how many more minutes you needed.

Run your program and enter whole numbers for the goal and minutes:

```powershell
python 01-basics/practice.py
```

| Daily goal | Minutes for the three days | Expected summary |
| --- | --- | --- |
| 20 | 15, 20, 25 | `Total: 60 / 60 minutes` and `Goal reached!` |
| 20 | 5, 10, 15 | `Total: 30 / 60 minutes` and `30 minutes short.` |

When both checks pass, compare your approach with [solution.py](solution.py).
