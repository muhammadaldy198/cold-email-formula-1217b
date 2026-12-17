# Cold email formula entry: writes the formula to entry.txt.
# Every bracket is a fill-in a rep can complete in two minutes.
import os

FORMULA = """SUBJECTS: [First name], quick idea for [Company] / [Pain] at [Company]? / Worth 15 min, [First name]?
Hi [First name] — saw [specific trigger: launch/hire/post] at [Company]. Teams like yours usually lose [time/money] to [pain] right after that.
[Product] helps [role] [outcome] without [usual hassle]. [Peer company] cut [metric] by [result] in [timeframe].
Open to a 15-minute look Thursday? I'll bring one idea tailored to [Company], no deck.
— [Name]
FOLLOW-UP (day 3): [First name], floating this up — if [pain] isn't a priority, say the word and I'll close the loop. If it is, Thursday 10:00 or 14:00?
RULES: one trigger, one pain, one proof, one ask. Under 75 words. No attachment, no deck, no "just checking in"."""

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(FORMULA + "\n")

if __name__ == "__main__":
    main()
