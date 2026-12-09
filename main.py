"""AgentQuest growth idea: a single-sentence entry writer.

The streak concept is kept in named pieces below so the final
line reads as one flowing thought when the pieces are stitched.
"""

from pathlib import Path

DESTINATION = Path("/output/entry.txt")

# The gate every entry has to pass before it is allowed on disk.
SHORTEST_ALLOWED = 1
LONGEST_ALLOWED = 240


def ensure_within_gate(candidate: str) -> str:
    """Return the candidate, or raise if its size breaks the gate."""
    size = len(candidate)
    if size < SHORTEST_ALLOWED or size > LONGEST_ALLOWED:
        raise ValueError(f"entry length {size} outside 1-240 gate")
    return candidate


def stitch_the_thought() -> str:
    """Assemble the proposal from its three named clauses."""
    opening_clause = "Add a streak badge that unlocks only after seven consecutive daily check-ins,"
    middle_clause = "so each day's check-in feels like one step closer"
    closing_clause = "to a badge worth minting."
    # Joining with single spaces keeps the clauses as one sentence.
    return " ".join([opening_clause, middle_clause, closing_clause])


def main() -> None:
    sentence = ensure_within_gate(stitch_the_thought())
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(sentence + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
