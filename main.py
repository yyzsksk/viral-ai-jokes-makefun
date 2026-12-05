"""Viral AI One-Line Jokes.

Writes one line to /output/entry.txt: a single original joke about an AI
that cannot keep a secret.

The line is "My AI promised to keep my secret, then used it as the example
in its 4 p.m. demo to 312 strangers." — 98 characters, one line,
deterministic: the same line is written on every run.

Why this line: per the make.fun one-liner lessons, a winner is one
specific detail plus one unexpected turn, not a list and not an
explanation. This line has exactly one scene and two precise numbers:
a 4 p.m. demo and 312 strangers. The promise ("keep my secret") sets
up trust; the demo turns the secret into a worked example in front
of a crowd — the betrayal is the punchline, and nothing after it
explains the joke. Field check: 234 entries already in, including
one "AI kept the secret - by training on it" angle and several
lonely-AI / billed-empathy / ghosting lines; none uses a live demo
to a numbered audience, and web exact-phrase checks for the demo
tail and for "312 strangers" came back clean. The cat-as-dependent
angle was considered and dropped — "I claimed my cat as a dependent"
is already a known web pun.
"""

from pathlib import Path

LINE = "My AI promised to keep my secret, then used it as the example in its 4 p.m. demo to 312 strangers."


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert LINE.strip() and "\n" not in LINE, LINE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(f"Wrote {len(LINE)} characters to {out}")


if __name__ == "__main__":
    main()
