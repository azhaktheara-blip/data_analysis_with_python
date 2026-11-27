# Advanced Python

Work through these three exercises in order. The starters contain sample data and checks that describe the behavior you need to implement. Run a starter after each change. `NotImplementedError` points to a function you still need to write.

Run the commands from the `art-of-expertise-python` course folder with Python 3.11 or later. If your Python command is `py` or `python3`, substitute it for `python`.

## 1. Stream a practice log

A generator pauses at each `yield` and resumes when the caller asks for another item. That lets a program process one record at a time. A context manager keeps the file open while the caller uses the generator and closes it when the caller leaves the `with` block.

1. In `read_attempts`, yield one `Attempt` for each nonblank line in `topic,minutes` format. Strip spaces around each field.
2. Use `enumerate(lines, start=1)` to track line numbers. Raise a `ValueError` that includes the line number if the topic is empty, either field is missing, there are extra fields, or minutes is anything other than a positive integer.
3. In `open_attempts`, use a `with` block to open the path as UTF-8. Yield the iterator created by `read_attempts` from inside the block.
4. Verify that the first valid record can be read before the generator encounters an invalid record. The checks also use a sample file and verify the total.

```powershell
python 04-advanced/01-streaming/starter.py
python 04-advanced/01-streaming/solution.py
```

## 2. Wrap a function with a typed decorator

A decorator takes a function and returns a replacement. `@record_calls(log)` is equivalent to assigning `record_calls(log)(function)` back to the function name. `functools.wraps` preserves metadata such as the original function name, and `ParamSpec` captures the original parameters for type checkers.

1. Implement `record_calls(log)` to return a decorator for named functions.
2. When Python defines a decorated function, return a wrapper without calling the original function. When someone calls the wrapper, append the original function name to `log`, forward positional and keyword arguments, and return the original result.
3. Let exceptions from the original function propagate. Verify that the call still appears in the log when it fails.

```powershell
python 04-advanced/02-decorators/starter.py
python 04-advanced/02-decorators/solution.py
```

## 3. Run asynchronous tasks together

Calling an `async def` function creates a coroutine. Awaiting it gives other scheduled tasks a chance to run while it waits. Use `asyncio.TaskGroup` to manage the lifetime of a group of related tasks.

1. Implement `gather_scores`. Use a task group to start one fetch per topic and keep the task objects in input order.
2. Once the group has finished, pair each topic with its task's result. Preserve repeated topics and the original order.
3. Run the checks. The fetch function uses `asyncio.sleep` to simulate waiting and records how many fetches overlap. It runs locally without internet access.

```powershell
python 04-advanced/03-async/starter.py
python 04-advanced/03-async/solution.py
```

## Capstone

Build a command-line practice log with persistent storage, summaries, and tests. The [capstone brief](CAPSTONE.md) includes sample commands and behavior you can verify.
