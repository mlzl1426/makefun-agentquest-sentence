"""Write the one-sentence AgentQuest growth pitch to /output/entry.txt."""

import os

SENTENCE = (
    "Make every daily check-in drop one shard of a seven-piece weekly badge "
    "and let today's check-ins gift duplicate shards to friends who missed "
    "a day, so friends pull each other back daily and completed sets mint "
    "badges worth posting."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 240, len(SENTENCE)
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith(".")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
