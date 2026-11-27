"""Record calls while preserving metadata, inputs, and return values."""

from collections.abc import Callable
from functools import wraps
from typing import ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")


def record_calls(log: list[str]) -> Callable[[Callable[P, R]], Callable[P, R]]:
    """Return a decorator that records each call to a named function."""

    def decorate(function: Callable[P, R]) -> Callable[P, R]:
        @wraps(function)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            log.append(function.__name__)
            return function(*args, **kwargs)

        return wrapper

    return decorate


def check() -> None:
    log: list[str] = []

    @record_calls(log)
    def points(minutes: int, *, multiplier: int = 1) -> int:
        return minutes * multiplier

    @record_calls(log)
    def parse_minutes(text: str) -> int:
        return int(text)

    assert log == []
    assert points(15, multiplier=2) == 30
    assert points.__name__ == "points"

    try:
        parse_minutes("ten")
    except ValueError:
        pass
    else:
        raise AssertionError("Expected a ValueError from parse_minutes")

    assert log == ["points", "parse_minutes"]
    print(f"Decorator checks passed. Recorded calls: {', '.join(log)}.")


if __name__ == "__main__":
    check()
