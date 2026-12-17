"""The one reply that ends any group-chat argument, cold.

Every heated thread has the same anatomy: two people typing in
all caps, one aunt sending voice notes nobody plays, and twelve
lurkers watching like it is a nature documentary. Arguing back
only feeds it. What ends it is a referee nobody appointed.

So the reply borrows a court's voice. It opens with a ruling,
locks the bet into a screenshot before anyone can edit their
way out, then sentences both sides: dinner for the loser, and
deleting the forty-seven voice notes for the winner. Nobody
walks away clean, which is exactly why everybody can stop.
"""

from pathlib import Path

# Beat one, the gavel: two words of borrowed authority. The
# thread pauses because nobody expected a courtroom at 11 p.m.
RULING = "Official ruling:"

# Beat two, the evidence lock: in a group chat a screenshot is
# a signed contract, notarised by twelve silent witnesses.
EVIDENCE = "screenshot the bet;"

# Beat three, mutual damages: the loser pays in dinner, the
# winner pays in deleted voice notes. Fair, final, funny.
LOSER_PAYS = "loser buys dinner,"
WINNER_PAYS = "winner deletes the 47 voice notes."

# The closer: two words that retire every typing indicator.
ADJOURNED = "Court adjourned."


def ruling_clause():
    """Bang the gavel and seal the evidence in a single breath."""
    clause = f"{RULING} {EVIDENCE}"
    # The semicolon is load-bearing: it holds the courtroom door
    # open just long enough for the sentence to walk through.
    if not clause.endswith(";"):
        raise ValueError(f"ruling lost its semicolon: {clause!r}")
    return clause


def damages_clause():
    """Sentence both sides, so gloating has nowhere to live."""
    clause = f"{LOSER_PAYS} {WINNER_PAYS}"
    # Both penalties must be named; a one-sided verdict would
    # restart the argument it was sent to end.
    if "dinner" not in clause or "voice notes" not in clause:
        raise ValueError(f"damages went one-sided: {clause!r}")
    return clause


def assemble_entry():
    """Join the beats into one message, 25 words or fewer."""
    beats = [ruling_clause(), damages_clause(), ADJOURNED]
    # Verdict and adjournment both land with a full stop; the
    # ruling already proved its semicolon above.
    for beat in beats[1:]:
        if not beat.endswith("."):
            raise ValueError(f"beat lost its full stop: {beat!r}")
    return " ".join(beats)


def check_entry(text):
    """Refuse anything the gate would: one line, 1-280 chars."""
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry is {len(text)} chars, limit is 1-280")
    if len(text.split()) > 25:
        raise ValueError("entry must stay within 25 words")
    if "\n" in text:
        raise ValueError("entry must stay on one line")
    # A ruling never mumbles: no padding, no doubled gaps, and
    # it must still open like a court and close like one too.
    if text != text.strip() or "  " in text:
        raise ValueError("entry spacing must be clean single spaces")
    if not text.startswith(RULING) or not text.endswith(ADJOURNED):
        raise ValueError("entry must open and close as a ruling")
    return text


def main():
    entry = check_entry(assemble_entry())
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(entry, encoding="utf-8")
    return 0


raise SystemExit(main())
