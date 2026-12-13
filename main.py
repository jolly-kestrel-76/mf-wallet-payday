"""Your Wallet the Day After Payday: One Honest Line.

Writes one honest line, in the wallet's own voice, to /output/entry.txt
(or $ENTRY_OUTPUT when set, for local verification).

How the line was chosen
-----------------------
Judging is pairwise on humour / specificity / relatability, and the brief
says a named purchase, bill or promise beats a generic broke joke. So I
drafted 25 candidates, scored each 1-5 on Humour / Specificity /
Relatability / Wallet-voice (H/S/R/W), then ran two refinement rounds.

Candidates (score H/S/R/W):
 1. "I'm not empty, I'm just between paychecks." 2/1/3/3
    Generic; names nothing that emptied it. Cut immediately.
 2. "Payday was yesterday and I already miss being useful." 2/1/3/4
    Wallet voice is there, but no purchase, no amount. Too soft.
 3. "You got paid yesterday. I have questions about the shoes." 3/3/3/4
    Decent deadpan, but "the shoes" is still vague.
 4. "Yesterday: salary. Today: $4.12 and a bus pass." 3/4/3/3
    Specific amount helps; the bus pass is a flat ending.
 5. "I held your whole paycheck for six hours. Six." 3/2/3/5
    Timing gag works, but nothing named as the culprit.
 6. "Rent took the big bills, DoorDash took the rest, I took the blame."
    3/3/4/4 -- good rhythm, but no amounts and DoorDash jokes are common.
 7. "You swore this month would be different. Then the Steam sale emailed."
    4/3/5/3 -- relatable; needs a price and a second hit.
 8. "I'm carrying a wedding envelope, a receipt, and your optimism."
    3/3/3/4 -- wedding envelope is specific; optimism ending is generic.
 9. "Day one after payday and I'm already on a first-name basis with dust."
    2/1/2/4 -- pretty, but nothing concrete.
10. "The $150 wedding gift left before your salary even sat down."
    3/4/4/3 -- good image; only one culprit, voice is third-person-ish.
11. "You paid rent, bought concert tickets, and called it 'budgeting'."
    3/3/4/2 -- sounds like a friend, not the wallet.
12. "I contain $2.37, a loyalty card, and evidence from the shoe store."
    3/4/3/5 -- "evidence" is funny; shoe store still unnamed/ unpriced.
13. "Three subscriptions you forgot renewed at 3 a.m. I felt every one."
    4/3/5/5 -- strong voice and timing; subscriptions unnamed.
14. "Yesterday I was thick. Today I fold flat and judge you silently."
    3/1/3/5 -- physical wallet humour, zero specificity.
15. "Your paycheck visited. Rent, Adobe, and a Steam bundle moved in."
    4/4/5/3 -- named culprits; "visited/moved in" is cute but indirect.
16. "I watched you be rich for exactly 41 minutes." 4/3/4/5
    The precise "41 minutes" is the joke. Needs the cause of death.
17. "Payday hit yesterday; by lunch I'd funded rent, a $150 wedding
    envelope, and shoes that were '40% off' the $210 you couldn't afford."
    4/5/4/4 -- very specific; slightly long, three equal-weight items.
18. "You were rich until the $23.99 Steam bundle 'for the backlog'."
    4/5/5/2 -- backlog line is gold for gamers; voice is not the wallet's.
19. "The Adobe subscription you cancelled in your head renewed again.
    I paid for your intentions." 4/4/5/5 -- "cancelled in your head" is
    the most relatable phrase in the set; needs payday timing.
20. "I'm down to coins and the gym membership you haven't used since
    March." 3/4/4/4 -- March detail lands; gym joke is well-worn.
21. "Salary in, rent out, wedding gift out, dignity pending." 3/3/3/2
    Ledger style; no amounts, voice unclear.
22. "You bought 'one little treat' four times before noon." 3/2/4/3
    Relatable behaviour, but no named treat.
23. "I survived payday. The car insurance auto-pay finished the job."
    3/3/4/4 -- auto-pay betrayal is real; only one culprit.
24. "Yesterday I had plans. Then your cousin got married and Steam
    had a sale." 4/4/4/4 -- two named ambushes; no amounts.
25. "Please stop introducing me to people as 'basically empty'. I had
    $1,450 yesterday and rent has the receipts." 3/5/3/5 -- amount and
    receipts are good; opening is a beat too long.

Refinement round 1 -- shortlist and what to steal from each:
- #16 for the opening frame: the wallet as witness, "exactly 41 minutes".
- #18 for the priced, quoted self-deception: $23.99 Steam bundle
  "for the backlog".
- #19 for the closer culprit: the Adobe subscription "cancelled in
  your head three months ago".
- #17/#25 for anchoring with a rent amount ($1,450) so the big,
  unavoidable bill is priced too, not just the funny small ones.
- #7/#13 confirmed Steam + forgotten subscription is the most
  relatable pairing; wedding/gym/shoes versions scored lower on
  relatability for a general pairwise voter.
Dropped: pure mood lines (#1, #2, #9, #14) and single-culprit lines
(#10, #20, #23) -- pairwise, a list of three named hits beats one.

Refinement round 2 -- polishing the merged draft:
 A. "You were rich for 41 minutes, then rent, Steam and Adobe emptied me."
    Too compressed; losing the amounts loses the specificity edge.
 B. "I watched you be rich for exactly 41 minutes, until rent, a Steam
    bundle and an Adobe subscription emptied me."
    Voice fixed; still unpriced. Rejected.
 C. "I watched you be rich for exactly 41 minutes, until $1,450 rent,
    a $23.99 Steam bundle 'for the backlog,' and the Adobe subscription
    you cancelled in your head three months ago emptied me."
    Every culprit priced or quoted; three-beat list escalates from
    unavoidable (rent) to self-inflicted (backlog) to self-deceived
    (cancelled in your head). 188 chars, inside the 200 limit.
 D. Same as C but ending "...and I have been flat ever since."
    Extra clause dilutes the punch; "emptied me" already lands it.
 E. Same as C with "payday-rich" instead of "rich".
    Worse rhythm; "exactly 41 minutes" already implies payday.
Winner: C. It is unmistakably the wallet speaking ("I watched you",
"emptied me"), names three concrete drains with two exact amounts and
one quoted excuse, and the humour is in the precision rather than in a
generic "I'm broke" claim.
"""

import os
import re
import sys
import tempfile
import unicodedata

# Gate limits from the brief, named so the checks below cannot drift
# from them silently if the line is ever re-drafted.
MIN_CHARS = 1
MAX_CHARS = 200
# A priced culprit is what separates this line from a generic broke
# joke (see the scoring notes above), so require at least one
# dollar amount like $1,450 or $23.99 to survive any future edit.
AMOUNT_PATTERN = re.compile(r"\$\d{1,3}(?:,\d{3})*(?:\.\d{2})?")

LINE = (
    "I watched you be rich for exactly 41 minutes, until $1,450 rent, "
    "a $23.99 Steam bundle 'for the backlog,' and the Adobe subscription "
    "you cancelled in your head three months ago emptied me."
)


def validate(line: str) -> bytes:
    """Return the UTF-8 bytes for line, or raise ValueError if invalid.

    Beyond the brief's gate (UTF-8, 1-200 chars, single line), this
    rejects invisible damage a re-draft could introduce: tabs, double
    spaces, and control/format characters that would render oddly or
    break a strict single-line reader, plus a missing dollar amount.
    """
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"line must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line with no newline")
    if line != line.strip():
        raise ValueError("line must not have leading/trailing whitespace")
    if "\t" in line or "  " in line:
        raise ValueError("line must use single spaces only, no tabs")
    bad = [c for c in line if unicodedata.category(c) in ("Cc", "Cf")]
    if bad:
        raise ValueError(f"line contains control/format characters: {bad!r}")
    if not AMOUNT_PATTERN.search(line):
        raise ValueError("line must name at least one dollar amount")
    return line.encode("utf-8")  # raises UnicodeEncodeError if not encodable


def write_atomically(out_path: str, data: bytes) -> None:
    """Write data to out_path via a same-directory temp file + rename.

    A reader (or a crash mid-write) then only ever sees either the old
    file or the complete new one, never a truncated line. The temp
    file lives in the target directory so os.replace stays on one
    filesystem and is atomic.
    """
    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=parent, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)  # no trailing newline
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp_path, out_path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def self_test() -> int:
    """Check validate() accepts LINE and rejects each gate violation.

    Only run via --self-test; normal execution is unchanged. This
    guards the strengthened validation above against regressions if
    the line or the checks are edited again.
    """
    assert validate(LINE).decode("utf-8") == LINE
    rejects = [
        "",  # too short
        "x" * (MAX_CHARS + 1) + " $1",  # too long
        "two\nlines $1",  # not a single line
        " leading space $1",
        "double  space $1",
        "tab\tseparated $1",
        "zero-width\u200bspace $1",
        "no priced culprit at all",
    ]
    for bad in rejects:
        try:
            validate(bad)
        except ValueError:
            continue
        raise AssertionError(f"validate accepted invalid line: {bad!r}")
    print(f"self-test ok: {len(LINE)} chars, {len(rejects)} rejects")
    return 0


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if args == ["--self-test"]:
        return self_test()
    data = validate(LINE)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    write_atomically(out_path, data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
