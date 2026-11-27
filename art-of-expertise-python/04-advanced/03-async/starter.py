"""Practice fetching several scores concurrently with a task group."""

import asyncio
from collections.abc import Callable, Coroutine, Iterable
from typing import Any


async def gather_scores(
    topics: Iterable[str],
    fetch: Callable[[str], Coroutine[Any, Any, int]],
) -> list[tuple[str, int]]:
    """Fetch a score for each input topic and return results in input order."""
    # TODO: Create tasks in an asyncio.TaskGroup and then read their results.
    raise NotImplementedError("Implement gather_scores")


async def check() -> None:
    score_by_topic = {"loops": 80, "functions": 95}
    in_progress = 0
    peak_overlap = 0

    async def fetch(topic: str) -> int:
        nonlocal in_progress, peak_overlap
        in_progress += 1
        peak_overlap = max(peak_overlap, in_progress)
        try:
            await asyncio.sleep(0.02 if topic == "loops" else 0.01)
            return score_by_topic[topic]
        finally:
            in_progress -= 1

    topics = iter(["loops", "functions", "loops"])
    scores = await gather_scores(topics, fetch)
    assert scores == [("loops", 80), ("functions", 95), ("loops", 80)]
    assert peak_overlap == len(scores), "The fetches should run concurrently"
    assert in_progress == 0
    assert await gather_scores([], fetch) == []
    print(f"Async checks passed. Scores: {scores}")


if __name__ == "__main__":
    asyncio.run(check())
