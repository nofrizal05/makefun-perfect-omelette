"""One Pan, One Perfect Omelette - make.fun entry.

Prints one complete omelette recipe: exact amounts, step-by-step cooking
with times and heat, two variations and three tips for a fluffy, golden,
never-rubbery omelette.
Stdlib only. Deterministic: the entry text is a fixed constant.
"""

import os

TEXT = (
    'One Pan, One Perfect Omelette' + "\n" +
    '' + "\n" +
    'For 1: 3 eggs, 1 tbsp milk, 20 g butter, 50 g grated cheese, 2 tbsp diced ham or mushrooms, salt, pepper, chives.' + "\n" +
    '' + "\n" +
    '1. Beat eggs with milk, salt and pepper until just mixed, 30 seconds. 2. Melt butter in a pan on medium-low until foaming, not brown. 3. Pour in eggs, stir slowly with a spatula for 1 minute until softly set. 4. Scatter cheese and filling over one half, cook 1 more minute. 5. Fold, slide onto a warm plate, rest 30 seconds.' + "\n" +
    '' + "\n" +
    'Variations: (a) spinach and feta with a pinch of nutmeg; (b) smoked salmon and cream cheese, no extra salt.' + "\n" +
    '' + "\n" +
    'Tips: 1. Never cook on high heat — rubber lives there. 2. Take it off just before it looks done; it finishes on the plate. 3. A warm plate keeps it golden, a cold one turns it grey.'
)


def validate_text(text: str) -> None:
    """Guard: the entry must be non-blank and within its character gate."""
    if not isinstance(text, str):
        raise ValueError(f"text must be a string, got {type(text).__name__}")
    if not text.strip():
        raise ValueError("entry text must not be blank")
    if not 1 <= len(text) <= 1000:
        raise ValueError(
            f"entry text must be 1..1000 characters, got {len(text)}"
        )


def write_entry_file(text: str) -> None:
    """Best-effort write of the text to /output/entry.txt.

    Tries /output first, then ./output; swallows every failure, so the
    stdout output and exit code are never affected by the filesystem.
    """
    for out_dir in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            with open(
                os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8"
            ) as f:
                f.write(text + "\n")
            return
        except OSError:
            continue


def main() -> None:
    validate_text(TEXT)
    print(TEXT)
    write_entry_file(TEXT)


if __name__ == "__main__":
    main()
