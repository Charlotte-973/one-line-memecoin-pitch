"""One-Line Memecoin Pitch -- make.fun entry.

Writes a single invented memecoin name + one-sentence pitch (1-160 chars)
to $MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic, stdlib only, no network.
"""

import os
import stat

# ---------------------------------------------------------------------------
# Shortlist -- 5 candidates invented fresh in this session, duelled below.
#
# 1. SORRY ($SRY): the first coin that apologizes after every crash.
#    It means it. It will do it again.
# 2. FORGOTPASS ($OOPS): the coin nobody can sell, because nobody remembers
#    the password. Scarcity, guaranteed by amnesia.
# 3. SNOOZE ($ZZZ): the only coin that pumps while you sleep. The best
#    trading strategy is a nap.
# 4. MUTED ($MUTE): backed 1:1 by unread group chats you will never open.
#    The supply only grows.
# 5. GYMJAN ($JAN): backed by gym memberships nobody uses. The most stable
#    asset in fitness.
#
# Duel (against the judge brief, most important criterion first):
# - Name and pitch need each other: SORRY wins outright -- the apology IS
#   the coin; FORGOTPASS is close, but its second sentence ("Scarcity...")
#   explains the joke instead of letting name + pitch do it. SNOOZE, MUTED
#   and GYMJAN all work, but their names are labels for the joke rather
#   than the joke itself.
# - Joke lands on first read: SORRY pays off in one beat -- crash, apology,
#   "it will do it again" -- a three-hit rhythm every crypto holder has
#   lived. FORGOTPASS needs a beat to parse; SNOOZE leans on the familiar
#   "sleep = money" gag.
# - Name sticks / quotable: "SORRY" is a word everyone already says daily,
#   now rebranded as a ticker -- the easiest name here to repeat tomorrow.
#   FORGOTPASS and GYMJAN are clunkier; MUTED is forgettable as a word.
# - Straight-faced real pitch: SORRY reads like a genuine feature list
#   ("the first coin that apologizes after every crash") delivered deadpan,
#   with a promise ("It will do it again") that is also the threat.
#   GYMJAN's "most stable asset in fitness" is the same trick but weaker.
# - Fresh angle: none of the five touches dog/moon/Elon/Pepe. SORRY's
#   angle -- a coin with a customer-service apology loop -- is the least
#   travelled; SNOOZE's sleep-pump is the closest to a stock crypto joke.
#
# Winner: #1 SORRY. The name is the punchline, the pitch is the apology,
# and the promise is that it will crash again.
# ---------------------------------------------------------------------------

ENTRY_TEXT = (
    "SORRY ($SRY): the first coin that apologizes after every crash. "
    "It means it. It will do it again."
)


def main() -> None:
    text = ENTRY_TEXT
    assert 1 <= len(text) <= 160, "entry must be 1-160 characters"
    assert text.strip(), "entry must not be only whitespace"
    # One line only: the judge reads a single text and the gate counts
    # characters, so a stray newline would break the one-line pitch.
    assert "\n" not in text and "\r" not in text, "entry must be a single line"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
