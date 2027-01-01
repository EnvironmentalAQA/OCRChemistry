# OCR A Level Chemistry A (H432) — revision site

Open `site/index.html`, or serve it (`python -m http.server 8793 --directory site`; launch config `ocrchem-site`
in `Downloads\.claude\launch.json`).

## What is in it

- **40 topic pages**, one per spec sub-section (1.1, 2.1.1 … 6.3.2), each with the spec requirements, our
  structured questions with OCR-style mark schemes, interactive multiple choice, and **every real OCR question on
  that topic** (cropped from the papers, with the mark-scheme rows one click away).
- **Real past papers**: all 27 H432 papers June 2017 – June 2025 + sample papers, mark schemes, examiners' reports
  and the Data Sheet (`official-papers/`), browsable question by question (`site/paper/`).
- **Mock papers**: 12 × Paper 1, 12 × Paper 2, 10 × Paper 3, online (timer, self-marking, saved score) and as
  exam-style PDFs with separate mark schemes.
- **Difficulty 1–5** on every question and every part (1 Foundation ≈ E–D … 5 Stretch ≈ A*).
- **Build a paper** (`builder.html`, code in `gen/builder.py`): tick any topics, set total marks, the real-OCR/practice split,
  difficulty range and multiple choice on/off; it assembles Section A (real OCR question parts) and Section B (our questions),
  each hitting its mark total exactly, spread across the chosen topics, with timer, self-marking, print (with or without
  mark schemes) and a link that recreates the same paper. Runs entirely in the browser from `data.js`.
  **Download paper PDF / mark scheme PDF** (jsPDF, `gen/builder_pdf.py`): exam layout with questions renumbered 01, 02 …,
  real OCR parts from `past/nonum/` (crops with OCR's question numbers and page-turn notes painted out, made by
  `tools/past.py --crops`), our questions from `site/qimg/` (pre-rendered by `gen/qimages.py`, cached by content hash);
  true-size placement, page breaks only at blank rows, cover, Turn over, answer page; landscape mark scheme.
  PDF-making needs the site served over http (double-click `Open site.bat`); `tools/devserver.py` adds POST /__save for tests.
- Quick-fire practice, search, progress tracking (Needs work / Secure), dark mode. State lives in localStorage.

## Pipeline

```
python tools/fetch_ocr.py       # download every H432 QP/MS/ER, data sheet and the spec from ocr.org.uk -> official-papers/
python tools/past.py --crops    # parse every paper: questions, parts, marks (checked = 100/100/70), MCQ keys, crops -> data/past.json, past/img/
                                # (part (a) crops start at the question number so the introduction is included; later parts carry a shaded context block)
python tools/group_crops.py     # parts of one question on the same topic -> one longer crop (gen/pastidx.py group); rerun when topics change
python build.py                 # everything -> site/   (--no-pdf for a fast HTML-only build; --mocks N)
```
Text of each PDF (for the parser / examiners' reports) is in `text/` (pymupdf extraction).

## Layout

```
bank/topics.py          topic tree from the spec + keyword rules used to sort real OCR questions
bank/past_overrides.py  hand-fixed topics for real questions the keywords misplace
bank/m1_* … m6_*.py     our question bank, one file per spec area (QUESTIONS = structured, MCQS = multiple choice)
bank/why/*.txt         multiple-choice explanations: past_* = worked answers to the real OCR questions, practice_* = why the
                        other options are wrong (name options by content, not letter: build.py shuffles them)
bank/p3_unified.py      synoptic questions written for H432/03 (p3=True)
bank/stretch.py         hard / stretch questions (difficulty 4-5) under their spec topics
bank/figures_extra.py   exam presentation added to questions: structures, flowcharts with boxes, 'complete the mechanism'
                        starting structures, sketch axes (Ax), TLC plates, MCQ options drawn as structures, answer-line labels
gen/model.py            Q / P / M and figure classes (T table, S structure, Scheme, C graph, Sp spectrum)
gen/chem.py             formula markup: {H2SO4} {SO4^2-} mol dm^-3 K_a ->  <=>
gen/figures.py          RDKit skeletal formulae, matplotlib graphs on graph paper, IR / NMR / mass spectra
gen/pastidx.py          topic + difficulty for every real OCR question (difficulty from examiners' report wording + demand)
gen/mocks.py            mock assembler (see below)
gen/pdf.py, gen/site.py, gen/assets.py   PDF and HTML output
tools/fftest.html       Firefox self-test: copy into site/ and run headless Firefox --screenshot on it
```

## Writing questions

```python
Q("513-03", "acids-buffers", title="Buffer solutions", intro="...", figs=[T([...], [[...]])],
  parts=[P("Calculate the pH of the buffer.", 2, ["[H+] = Ka × [HA]/[A-] = ...", "pH = 4.63"], d=2, answer="4.63", unit=""),
         P("...", subs=[P("...", 1, ["..."], d=1), ...]),
         P("Explain ...", 6, ["<b>Strand</b>: indicative point", ...], lor=True, levels=[L3, L2, L1])])
M("513-M07", "acids-buffers", "Stem ...", ["opt A", "opt B", "opt C", "opt D"], "B", d=1, why="...")
M("...", "...", "Which statement(s) ...?", statements=["...", "...", "..."], answer="B", d=2, why="...")
```
Rules checked by `build.py`: unique ids; valid topics; every part has marks and enough marking points
(lines starting `ALLOW`, `IGNORE`, `DO NOT ALLOW`, `Note:` go to the guidance column); level-of-response parts are 6
marks; MCQs have 4 distinct options and an explanation. Check calculations numerically and structures/E-Z/formulae
with RDKit before adding. MCQ answer letters are spread over A–D at load time (`build.balance`), so write the
answer wherever it falls.

## Exam-paper layout

Mock and topic PDFs follow the look of an OCR paper: cover with candidate boxes and page count, Section A answer boxes,
bold (a)/(i) labels, dotted lines ending in [n], calculations with blank working space and a labelled answer line
("pH = ........ [2]", label chosen from the wording or `P.alabel`), framed boxes for drawn structures, "Turn over",
END OF QUESTION PAPER and a lined additional-answer page. Figure types: S (RDKit skeletal / displayed formula),
Scheme (row with arrows; "box" = empty box to fill in), Ax (enthalpy profile / Boltzmann / sketch axes), TLC, C, Sp, T.

## Mock structure (to the spec)

- **Papers 1 and 2** (100 marks, 2 h 15 min): Section A = 15 MCQs from the paper's modules (P1: 1, 2, 3, 5; P2: 1, 2, 4, 6);
  Section B = exactly 85 marks, 6–9 questions, exactly two 6-mark level-of-response parts, no topic twice, at least two
  questions from each of the paper's main modules. Short bank questions from the same spec section are merged into
  one themed question ("This question is about …"), as OCR does.
- **Paper 3** (70 marks, 1 h 30 min): 5–6 questions, at least three written as synoptic P3 questions, 1–2 extended
  responses, at least four modules.

Real OCR material is © OCR; everything in `bank/` is original. Built November 2026.

## Old-specification papers

Questions from the OCR Chemistry A H034/H434 (F321, F322, F324, F325) papers that still test the current specification sit beside the current ones:
on the topic pages, in an "Older specification papers" section of past.html with one page per paper in `site/old/`,
and in the paper builder (its old-specification select: current papers first, old ones fill gaps, by default).
The old PDFs are linked at their source, not copied.

```
python tools/fetch_legacy.py              # download the old papers + mark schemes listed in bank/legacy_spec.py (official-papers/legacy/)
python tools/legacy.py                    # split them into questions -> data/legacy_raw.json
python tools/legacy.py --crops --pdfdata  # question / mark-scheme crops + print data
python build.py                           # gen/legacy.py matches each question to the current topics
```

`bank/legacy_spec.py` holds the sources, OFFSPEC patterns (content no longer on the specification, always left out)
and keyword tweaks; a question is kept only when most of its marks match a current topic. Papers whose marks do not
add up, or whose mark scheme cannot be matched, are skipped.

## A* deep dives

`deep/*.py` holds the A* deep dives: step-by-step breakdowns, SVG diagrams, step-through animations, full-marks model answers
and self-tests (the block types are listed at the top of `tools/deepdive.py`; `deep/_svg.py` has the drawing helpers).
`python tools/deepdive.py` injects them into the built notes and topic pages and adds `site/deep.css` and `site/deep.js`;
`build.py` runs it at the end, and running it again replaces what it added.
