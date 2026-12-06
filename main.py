"""One Line, One Excuse — a make.fun entry.

One funny one-line excuse for missing a meeting: the Wi-Fi
divorce. Writes the line to entry.txt.
"""
import os

TEXT = "Sorry I missed the meeting — my Wi-Fi filed for divorce and took the router, the password, and my will to reconnect."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
