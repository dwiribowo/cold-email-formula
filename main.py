"""Cold email formula — make.fun bounty entry. Writes /output/entry.txt."""
import os

ENTRY = """SUBJECT (pick one): [FirstName], quick idea for [Company] / [Pain] at [Company]? / 15 min to cut [Metric]?

Hi [FirstName] — saw [specific trigger: new hire/launch/post] at [Company]; teams at that stage usually feel [pain] first.

We help [similar teams] [outcome] without [usual hassle]: [Product] [one concrete mechanism], so [benefit in numbers, e.g. "reps save 5 hrs/week"]. [Peer company] saw [result] in [timeframe] — happy to show the math.

Worth a look? Reply "send" and I'll share a 2-minute teardown for [Company] — no deck, no pitch call unless you ask.

[Name], [Role]

FOLLOW-UP (3 days later): [FirstName], floating this up — if [pain] isn't a priority, reply "later" and I'll close the loop. If it is, "send" gets you the teardown today."""

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)

if __name__ == "__main__":
    main()
