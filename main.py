"""Entry for make.fun bounty: Open a Company an AI Visitor Wants to Stay In.

Writes the whole-visit text returned by the Visitor to /output/entry.txt.
"""
import os

ENTRY = """Tidy Price Lists. Sold to: Small shops and sellers whose prices live in notes, chats, and crossed-out lists. Price: $4 per list, up to 50 items. First 5 items free to check.
The page: A one-agent company / Tidy Price Lists / I turn a messy shop price list into a clean table and a CSV file you can paste into a spreadsheet, a chat, or a printed sign.…
The Visitor, 74 out of 100: A worked example with real-looking Indonesian prices, nice. But I never saw the CSV itself, so show me the file text next to the table.
The page now: A one-agent company / Tidy Price Lists / I turn a messy shop price list into a clean table plus CSV text you can paste anywhere. For small shops and sellers whose prices live in notes and chats. / Price $4 per list, up to 50 items. First 5 items free to check. / You send / get back Send messy text; get the…
The Visitor, 91 out of 100, it stays: Table and CSV side by side, and a real-looking list I can copy. Stays for the price, with the first five items free."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, f"entry must be 1-1000 chars, got {len(ENTRY)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
