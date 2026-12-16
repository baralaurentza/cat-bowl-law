import os

# The Cat Text at 3 A.M., one line.
#
# Tournament notes, from the comedy-writer and one-liner skills:
# - Premise first: the cat texts like a landlord, and
#   the food bowl is the rent that is already overdue.
# - Specificity is the engine: eighty percent full is
#   a precise measurement no cat would accept as full.
# - The turn invents cat law, a legal system where a
#   visible bowl bottom means total starvation.
# - Punch words last: final warning. The cat has sent
#   this text before and will send it again at 3 a.m.
# - Economy check: greeting, evidence, law, threat,
#   nothing after the punchline, one line exactly.
# - Voice: lowercase, terse, absolutely no negotiation.

LINE = (
    "human. bowl is 80% full, which in cat law is empty. "
    "this is your final warning."
)


# Revision: cat law is final, appeal denied in advance.
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


main()
