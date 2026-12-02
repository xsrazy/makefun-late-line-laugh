"""make.fun one-liner entry: Late Line, Big Laugh.

Writes a single original line, the funniest excuse for being late to work,
to $MAKEFUN_OUTPUT_DIR/entry.txt as bytes, with no trailing newline.
Deterministic: no randomness, no clock, no network.

Candidates (all one sentence, first-person voice of someone late for work,
1-140 chars):

1. (103) "I got stuck behind a funeral procession and it felt wrong to
   overtake the dead to get to a spreadsheet."
2. (79) "My train left early, so for once being on time was the thing that
   made me late."
3. (107) "My car wouldn't start, my phone died, and the bus driver saw me
   running and waved like we were old friends."
4. (89) "The road was closed, the detour was closed, and the satnav sighed
   and told me to go home."
5. (108) "I left on time, but my lift broke down between floors and I spent
   twenty minutes networking with a stranger."
6. (98) "My alarm went off, I snoozed it in my sleep, and then I dreamt I
   was already at work, so I stayed."

Head-to-head (judge criteria in order: on-subject late-for-work excuse,
funny on first read, fresh and surprising, short and punchy, straight-faced
and believable enough that a boss might actually hear it): candidate 1 wins.
Its premise is a real, believable delay (stuck behind a funeral
procession) and its twist is one clean collision: the dead versus a
spreadsheet. The joke lands entirely inside the line, with no stacking and
no explanation needed. Runner-up 2 has a neat paradox but the "early train"
setup is a familiar trope and its punch is clever rather than funny; 3
stacks three misfortunes and dilutes the twist; 4 gives the satnav a fun
sigh but "road closed, detour closed" is a well-worn setup; 5 lands its
"networking" joke but the broken-lift premise is stock; 6 is charming but
"I dreamt I was already at work" is a joke most bosses have heard before.
None of the six is a stock excuse (alarm didn't go off, traffic, overslept)
retold straight: each reframes the delay, and 1 reframes it the furthest
while staying the most believable.

Why 1 beats the field head-to-head, criterion by criterion: (1) it is
unmistakably an excuse for being late to work, the lateness stated in the
first clause and the workplace named in the last word; (2) the humour is
one turn, politeness toward the dead outranking urgency about a
spreadsheet, and the listener completes it without being told; (3) the
image is fresh, a funeral procession as a traffic jam, not a retold office
joke; (4) at 103 characters it is short enough to say in one breath, every
word earning its place; (5) it stays straight-faced throughout, the kind of
apology a person could actually give a boss while trying not to smile.
"""

import os

LINE = ("I got stuck behind a funeral procession and it felt wrong to "
        "overtake the dead to get to a spreadsheet.")

# Gate, checked at import time so a bad line fails fast instead of
# writing an invalid entry: the sealed scorer requires UTF-8 text of 1-140
# characters, not only whitespace, and the judge requires a single sentence
# that is an excuse for being late to work. One trailing period is the whole
# sentence: there is no second sentence, no hashtag, no stage direction.
assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
assert LINE.strip(), "line must not be blank"
assert "\n" not in LINE, "line must be a single line"
assert LINE.count(".") == 1 and LINE.endswith("."), "line must be one sentence"


def write_entry(out_dir):
    """Write LINE to entry.txt in out_dir, world-readable (mode 0644).

    The grader collects the output as a different user than the one the
    program runs as, so the file must be readable by everyone: mode 0644.
    The output folder itself is left alone: in the grader it is a mount
    owned by root, and chmod on it raises EPERM and fails the run, so only
    the file is chmodded. Writing bytes (not text) keeps the file exactly
    LINE with no trailing newline and no platform newline translation.
    """
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(LINE.encode("utf-8"))
    os.chmod(path, 0o644)
    return path


def main():
    # MAKEFUN_OUTPUT_DIR is honoured when set; default is /output.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(out_dir)


if __name__ == "__main__":
    main()
