# The One-Sentence Office Joke-Off — one original office joke, one sentence, under 200 characters.
"""One-sentence joke entry for make.fun's The One-Sentence Office Joke-Off bounty.
The joke is exactly one sentence, under 200 characters, and original.
Running this file writes it deterministically to /output/entry.txt.
"""
import pathlib

JOKE = "Our boss said the meeting could have been an email, so we scheduled a meeting to discuss why the email needed a meeting."

def main():
    out = pathlib.Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(JOKE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
