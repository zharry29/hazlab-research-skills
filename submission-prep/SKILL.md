---
name: submission-prep
description: How to prepare a finished paper for submission to a conference, with a guide per venue (ACL Rolling Review first; ICML as a second, shorter guide). Covers reading the venue's current rules, the template and page limit, required sections, anonymity, the Responsible NLP checklist, the criteria area chairs use for desk rejection, anonymized code and data archives, the submission form, and what only the user can decide. Use when Harry or a student says a paper will be submitted to ARR, ACL, EMNLP, NAACL, EACL, ICML or another venue, asks to get a paper ready for submission, to switch a paper to another venue's template, to fill out the responsible checklist, to check a paper against desk-rejection criteria, or asks what is left before submitting. Use it together with the paper-writing skill (the writing itself) and the research skill (the study).
---

# Preparing a submission

A paper is ready to submit when it follows the venue's current rules, gives an area chair no ground to reject it without review, and has everything the form asks for. This skill is the procedure; the facts about each venue are in `references/`:

| Venue | Guide | Rules last read |
|---|---|---|
| ACL Rolling Review (ACL, EMNLP, NAACL, EACL, AACL, COLING) | `references/arr.md` | 2026-12-05 |
| ICML | `references/icml.md` | 2026-12-04 |

Rules change every cycle. **Read the venue's live pages before relying on a guide**, save a copy in the project (`external/<venue>/`), and update the guide and its date when something differs. Add a new file to `references/` for a venue that has none, in the same layout.

## Who decides what

Prepare everything; submit nothing. The upload, the author list, the reviewer or service nomination, the preprint choice, and any statement about people (who annotated, how they were recruited and paid, how AI was used) are the user's. Draft them, mark them as open, and ask. Recommend a track and contribution types and say why; the user confirms.

## Procedure

1. **Read the rules.** Call for papers, author instructions, the checklist page, the dates page, the AI policy. Note the deadline with its time zone, the page limit and what counts toward it, required sections, the template version, and how supplementary material is uploaded. If a page gives no day for a deadline, say so and ask the user what they know.
2. **Template and length.** Put the paper in the venue's official style in its anonymous mode; keep the previous venue's source under another name. Check where the main text ends with a script over the PDF, and look at the last content page (a first build after a style change can be wrong; build twice). Too long: cut, and report every cut. Too short: add substance from the appendix, not padding (`paper-writing`, Page limit).
3. **Required sections and statements.** Add what the venue requires (for example Limitations, an ethics or impact statement, an AI-use disclosure), in the place and under the title it requires.
4. **Screen for desk rejection.** Go through the venue's criteria one by one (for ARR, the area chairs' checklist in `references/arr.md`). Run:
   ```bash
   python ~/.claude/skills/submission-prep/scripts/screen_pdf.py paper.pdf --content-pages 8 --strings <username> <surname> <institution> <lab>
   python ~/.claude/skills/submission-prep/scripts/check_arxiv_refs.py paper/main.tex paper/refs.bib
   ```
   The first reports page size, where the sections start, the smallest text, hidden text, links, identifying strings and PDF metadata. The second confirms that every cited arXiv id resolves to the cited title. Then read the paper for what scripts cannot see: first-person self-citation, results that appear only in Limitations, sentences that admit an undocumented setup, a claim that the appendix contradicts.
5. **Independent review of the final draft.** Give a fresh reviewer the paper and the run records, not your conclusions (`research` skill, internal review). Ask for weaknesses, a consistency sweep after any restructuring, recomputed numbers, and a check of each new citation against its abstract. Fix what makes the paper stronger for its claim.
6. **Checklist or questionnaire.** Answer every item with a pointer to a section, in a file kept in the repo. Add to the paper what an honest "yes" needs. Mark the items that are the user's to state.
7. **Supplementary material.** Build anonymized archives with a script that replaces identifying paths and names and fails if any identifying string remains; rerun the number scripts inside the anonymized copy and compare with the paper's number files. Check how the venue wants them (ARR: software and data as two archives) and whether the size is acceptable; keep a small variant without bulky run records.
8. **Submission folder.** One folder holds exactly what goes up (PDF, archives, checklist answers) and one file with the form fields, the decisions made and by whom, and what still needs the user. Move anything stale to a `legacy/` subfolder. After any later change to the paper, say which of these were rebuilt.
9. **Report.** Lead with what is ready, then the list of what needs the user, each with what to do. Keep the conversation history and private notes out of the archives and out of git.

## Lessons that apply to every venue

- `screen_pdf.py` needs `pymupdf` (install it in the project's environment) and finds a section only by its exact heading: keep "Limitations" unnumbered (`\section*`), as in the ACL template.
- When the archive's code reads paths from environment variables, say so in its README and set them when rerunning the number scripts inside the unpacked copy; a check that fails for a missing planner path proves nothing.
- A venue switch is not only a template switch. What counts toward the page limit differs (Limitations counts at ICML and not at ARR), and so do the required statements.
- "Limitations" may not introduce results. Anything measured goes in the main text or the appendix.
- The AI-use disclosure must match what was actually done. Venues reject for misrepresentation, not for use.
- Citations get checked. A reference that does not exist, or does not say what it is cited for, is a ground for rejection; never write an entry from memory.
- Concurrent submissions by the same authors on a related topic must be disclosed and cross-cited. Ask the user; you cannot see their other papers.
- Sentences such as "no exact record was kept" or "not fully documented" read as a paper that does not know its own setup. Say what was measured and how.
- Annotators are people: report how many, how they were recruited and whether they were paid, and report their labels as given.
