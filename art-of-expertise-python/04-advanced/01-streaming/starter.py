"""Practice streaming records and managing a file's lifetime."""

from collections.abc import Iterable, Iterator
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Attempt:
    topic: str
    minutes: int


def read_attempts(lines: Iterable[str]) -> Iterator[Attempt]:
    """Yield a validated attempt for each nonblank line."""
    # TODO: Iterate over the input and yield attempts one at a time.
    raise NotImplementedError("Implement read_attempts")


@contextmanager
def open_attempts(path: Path) -> Iterator[Iterator[Attempt]]:
    """Keep the input file open while the caller consumes the iterator."""
    # TODO: Open path and yield a read_attempts iterator to the caller.
    raise NotImplementedError("Implement open_attempts")


def check() -> None:
    records = read_attempts(iter([" loops , 15 ", "functions,0"]))
    assert next(records) == Attempt("loops", 15)

    try:
        next(records)
    except ValueError as error:
        assert "line 2" in str(error).lower()
    else:
        raise AssertionError("A record with zero minutes should raise ValueError")

    for invalid in ("loops", ",10", "loops,5,20", "loops,ten", "loops,-5"):
        try:
            next(read_attempts([invalid]))
        except ValueError as error:
            assert "line 1" in str(error).lower()
        else:
            raise AssertionError(f"Expected ValueError for {invalid!r}")

    sample = Path(__file__).with_name("sample_attempts.txt")
    with open_attempts(sample) as attempts:
        assert sum(attempt.minutes for attempt in attempts) == 50
    print("Streaming checks passed. Total practice time: 50 minutes.")


if __name__ == "__main__":
    check()
