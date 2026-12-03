# Entry for "One Sentence, One Unpopular Truth" — a make.fun one-liner.
import os

TEXT = "The meeting that could have been an email was held anyway, because the email would have needed a decision."
LIMIT = 140


def entry() -> str:
    text = TEXT.strip()
    assert text, "the truth must not be empty"
    assert len(text) <= LIMIT, "the truth is over the 140 character limit"
    return text


def main() -> None:
    text = entry()
    targets = {"/output/entry.txt"}
    base = os.environ.get("OUTPUT_DIR")
    if base:
        targets.add(os.path.join(base, "entry.txt"))
        targets.add(os.path.join(base, "output", "entry.txt"))
    for path in sorted(targets):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
