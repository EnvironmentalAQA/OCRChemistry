"""Multiple-choice explanations kept in bank/why/*.txt: a '## <question id>' line, then one point per line.

past_*.txt      one worked explanation per real OCR question (fixed option letters, so points may start 'B, C: …')
practice_*.txt  why the other options are wrong, added after the M(why=…) line; the options are shuffled at build
                time, so these name options by their content, never by letter
"""
import glob, os, re

from . import chem

DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "bank", "why")
LEAD = re.compile(r"^((?:[A-D](?:(?:, | and )[A-D])*|(?:Statements?|Compound|Row|Molecule|Ion|Reagent) \d[^:]{0,24}):)")


def load(kind):
    out = {}
    for path in sorted(glob.glob(os.path.join(DIR, kind + "_*.txt"))):
        with open(path, encoding="utf-8") as f:
            for block in re.split(r"^## ", f.read(), flags=re.M)[1:]:
                qid, *lines = [x.strip() for x in block.splitlines() if x.strip()]
                if qid in out or not lines:
                    raise SystemExit(f"{path}: {qid} is repeated or empty")
                out[qid] = lines
    return out


PAST = load("past")
PRACTICE = load("practice")


def past_html(qid):
    return "".join(f"<p>{LEAD.sub(r'<b>\1</b>', chem.html(x))}</p>" for x in PAST.get(qid, []))
