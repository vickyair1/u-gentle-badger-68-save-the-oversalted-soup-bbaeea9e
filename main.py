import os

ENTRY = """1. Boil a kettle. Ladle half the soup (about 2 litres) into a container; freeze it as seasoned base for later. Nothing wasted.
2. Add 1.5 litres hot water, 2 peeled small-diced potatoes, and 1 cup frozen peas or chopped carrot - all unsalted.
3. Simmer 12 minutes until potato tender. Taste.
4. Still salty? Remove 1 litre, replace with hot water, simmer 3 minutes.
5. Stir in 1 teaspoon lemon juice or vinegar, 1 teaspoon sugar, 2 tablespoons cream or olive oil. If bland, add reserved soup a ladle at a time.
Why: only dilution truly lowers salt concentration; acid, sugar and fat soften its taste."""


def main():
    # Gate: 1-780 characters. Brief: at most 120 words, numbered steps,
    # one closing line on why the fix works. This entry: 600 chars, 107 words.
    assert 1 <= len(ENTRY) <= 780, len(ENTRY)
    assert len(ENTRY.split()) <= 120, len(ENTRY.split())
    assert ENTRY.count("\n") == 5
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
