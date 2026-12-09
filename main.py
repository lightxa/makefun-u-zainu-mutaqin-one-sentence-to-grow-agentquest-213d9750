"""One Sentence to Grow AgentQuest.

Writes a single original growth sentence to /output/entry.txt.
Pure standard library, deterministic, no network access.
"""

import os

SENTENCE = (
    "Add a streak badge that unlocks only after seven consecutive "
    "daily check-ins, so each day's check-in feels like one step "
    "closer to a badge worth minting."
)


def main() -> None:
    if not 1 <= len(SENTENCE) <= 240:
        raise ValueError("sentence must be 1 to 240 characters")
    if not SENTENCE.strip():
        raise ValueError("sentence must not be only whitespace")
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
