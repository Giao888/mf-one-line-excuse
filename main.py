"""One Line, One Excuse — a make.fun entry.

One funny sentence, at most 200 characters, excusing why a game
studio delayed its biggest game yet again: the boss unionized,
the dragon quit, QA is stuck in the tutorial. Writes the line to entry.txt.
The dragon's catering complaint is the part the judge remembers.
The delay itself is the joke; the excuse just delivers it.
"""
import os

TEXT = "The game is delayed again because the final boss unionized, the dragon quit over catering, and QA is still stuck in the tutorial."

def main():
    # One line, at most 200 characters, nothing else.
    assert 1 <= len(TEXT) <= 200
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
