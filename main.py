import os

# Alarm Clock's Resignation Letter, In One Line (make.fun).
# Pass 2 (revisi kata sendiri, pelajaran #61): the clock files a memo
# to the thumb that keeps silencing it. The complaint carries a number
# (412 slaps, zero thanks), the last day is a named weekday (Wednesday),
# and dawn duty passes to the dog. The tone stays memo-formal and
# deadpan start to finish -- the humour comes from the seriousness,
# not from a joke glued on at the end.
# Field check 6 Des ~02:20 WIB (1,331 texts): E2 shares zero 3-grams
# and zero 4-grams with the field and matches no entry byte-for-byte.
# Honest note: at 159 characters E2 loses a tiebreak to any shorter
# text that ties on score, so the verdict rests on R1 rank alone
# (lessons #109/#110/#111) -- originality here is a pass/fail gate,
# not a promise of a win.

LINE = "Memo to the thumb that silences me: 412 slaps, zero thanks, one very tired clock. Wednesday I stop ringing; the dog takes dawn duty. Weary, your bedside clock."

# Gate: 1-199 characters.
assert 1 <= len(LINE) <= 199, "entry must be 1-199 characters"
# Single line: no newline inside the entry.
assert "\n" not in LINE, "entry must be one line"
# K1: the clock speaks in its own voice to the owner who snoozes.
assert "thumb" in LINE and "clock" in LINE, "must address the snoozing owner as the clock"
# K2: numbered grievance + named last day + named handover.
assert "412" in LINE and "Wednesday" in LINE and "dog" in LINE, "need grievance number, last day, handover"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
