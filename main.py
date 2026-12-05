"""Write one poem about the last message never sent to /output/entry.txt.

The poem is baked in as a string constant. No network, no randomness,
no clock: both grader runs write the same bytes.
"""

from pathlib import Path

POEM = """I am the message you never sent.

You typed me at 2 a.m., thumb shaking
in the blue light, while the house slept
and the cursor blinked like a held breath.
Three lines. I miss you. I'm sorry. Stay.
Then you read me back and softened me —
miss you became hope you're well,
as if a kinder lie could stand in for the truth.

Each morning you open me like a door
you never walk through. I watch you text
everyone else — good morning, happy birthday —
easy words, sent without thinking twice,
while I stay here, the one true thing
you cannot bring yourself to send.

So here is the last of me: I was never the words.
I was the pause before them, the hand
that hovered over Send and chose silence instead.
Delete me, or send me. Just stop carrying me."""


def write_entry(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def main() -> None:
    write_entry(Path("/output/entry.txt"), POEM)


if __name__ == "__main__":
    main()
