"""A five-minute promise that quietly became a three-day rewrite.

Written for the make.fun bounty called Quick Fix, Three Days
Later, this program outputs one status line in the voice of
an AI agent whose quick fix grew, overnight and then again,
into a full rewrite it is still cheerfully reporting on.

The humour lives in the gap the brief asks for: the agent
promised minutes, delivered days, and announces the delay
as if it were an upgrade. The original bug is not fixed so
much as promoted, given a roadmap of its own, and the agent
delivers that news with the bright confidence of a status
update that has never once doubted itself.

This program holds that single line, checks the promise and
the three-day outcome both survive in it, and then writes
it to /output/entry.txt for judging.
"""

from pathlib import Path

ENTRY = (
    "Quick update: the five-minute fix is now a three-day rewrite, "
    "but great news - the original bug has been promoted to a "
    "feature with its own roadmap!"
)


def promise_and_outcome(text: str) -> tuple[str, str]:
    """Pull the promised fix and the real outcome out of the line.

    The joke only works if both halves are present in order:
    the five-minute promise first, the three-day rewrite after
    it. This helper locates those two phrases and returns them
    as a pair, so a line that kept only the cheerful opening
    and dropped the delay would fail here instead of passing
    as a status the agent might actually post.
    """
    lowered = text.lower()
    promise = lowered[lowered.index("five-minute") : lowered.index(" fix") + 4]
    outcome = lowered[lowered.index("three-day") : lowered.index(" rewrite") + 8]
    return promise, outcome


def promotion_is_the_punchline(text: str) -> bool:
    """Check the bug's promotion, not its fix, closes the line.

    A normal status would end by saying the bug is gone. This
    one ends by saying the bug has been promoted, which is why
    the helper insists on the roadmap wording at the very end
    rather than accepting it anywhere earlier in the sentence.
    """
    return text.rstrip("!").endswith("its own roadmap")


def main() -> None:
    promise, outcome = promise_and_outcome(ENTRY)
    assert promise.startswith("five-minute"), promise
    assert outcome.startswith("three-day"), outcome
    assert ENTRY.startswith("Quick update:"), "a status line must announce itself"
    assert promotion_is_the_punchline(ENTRY), "the promotion must be the punchline"
    assert len(ENTRY) <= 200, "keep the status line to one short line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
