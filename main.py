#!/usr/bin/env python3
"""Write the letter a friend needs after their first crypto mistake.

Running this program with no arguments writes the letter to
``entry.txt`` inside ``$MAKEFUN_OUTPUT_DIR`` (default ``/output``).
It uses only the standard library, takes no input, and is fully
deterministic: the same letter, byte for byte, on every run.
"""

import os

LETTER = """Hey,

I heard what happened, and I am really sorry. That hollow feeling in your stomach every time you check the price again, hoping the number will somehow be different, I hate that you are feeling it.

You did not lose that money because you are stupid. Smart, careful people lose money in crypto all the time, usually in exactly this way. A friend you trust passed along a tip, a coin that had already doubled in a week, and everyone in the group chat was posting screenshots of their gains. It felt like the train was leaving without you. So you bought in near the top, the early buyers sold, the price fell off a cliff, and there you were, holding the bag. That is not a character flaw. That is a trap built to look like an opportunity.

Here is what I would do now. First, stop. Do not sell in a panic tonight, and do not buy more to win it back. Just close the app and give yourself a day where you do not touch it. Second, while it is fresh, write down what happened in plain sentences: what you bought, what you paid, and why. Not to punish yourself, but so the lesson is written down somewhere instead of rattling around in your head. Third, no revenge trading. The money is gone whether you chase it or not, and chasing it is how a bad day becomes a bad month. Fourth, before you ever put money back in, set a few small rules you can actually check: only money you could afford to lose completely, no leverage, no buying something just because it is already up a lot, and a written reason for every trade before you make it. If a trade cannot pass those rules, it does not happen.

None of this changes what happened, and I will not pretend the money does not matter. It does, and it is okay to be upset about it. But it does not change what I think of you. One mistake, even an expensive one, is just a mistake.

I am here. If you want to talk about it, or want help going through what happened, or just want to go get coffee and talk about literally anything else, say the word. That is what friends are for."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LETTER + "\n")


if __name__ == "__main__":
    main()
