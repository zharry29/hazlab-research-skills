---
name: paper-writing
description: How to write a research paper that gets its findings across, for Harry, Harry's students and their agents. Part 1 is a short set of principles for students; Part 2 holds the detailed rules agents apply. Use when drafting, revising or reviewing any part of a paper (abstract, introduction, related work, methods, results, figures, tables, citations and BibTeX, appendix, submission checklists and preprints), in any project, or when a student asks how to write a paper.
---

# Paper writing

Part 1 is for students and agents. Part 2 tells agents which guidance to use for each task. For what makes the research worth publishing, see the `research` skill.

# Part 1. Principles (for students and agents)

**1. Write the paper from the start, and let it grow.** A paper can be written right after ideation and the literature review: write down the gap, the research questions (RQs) and a rough setup, and mark everything else as missing. It then grows with the study, as results come in, and shows at each point which claim the results support and which experiment is missing. Having an agent draft and maintain this running paper is acceptable and recommended (the `research` skill does this in every mode); a student who wants to practice writing can write it themselves. Either way, you must be able to stand by every sentence in it.

**2. The abstract and introduction each tell the whole story.** Explain what is hard, what earlier work left open, and why the design lets us answer it. Give at least one finding per research question and end on what follows. A reader should understand the scientific result without knowing the names of our datasets. The introduction earns its extra space with a concrete example, the reasoning behind the design and enough evidence to believe the findings.

**3. Organize the results by research question, and each RQ by findings.** Results and discussion go in one section, with one part per RQ. Each finding paragraph opens with a sentence that states the finding and closes with a sentence that says what it means and whether the behavior is desirable; never leave the reader asking "is that a problem?" In Results, back each finding with numbers (how many) and examples (what it looks like). Lead with two or three strong findings and end on one take-home message, kept the same in the abstract, the introduction, the summary of the results and the conclusion. Anything that does not help answer an RQ does not belong in the paper.

**4. Claim exactly what the evidence supports.** Trace every measurement to a script over the current results. Check the strongest apparent counterexample to each headline. A failure observed under one condition supports a claim about that condition. It takes more evidence to claim inability, necessity or a cause.

**5. Related work is organized by area.** Choose a few areas to survey. In each, give what a reader needs to understand the contribution, and how the closest work differs from yours. For a long paper, use 30 citations there as a rule of thumb. Take BibTeX entries from authoritative sources, never from memory.

**6. Figures carry the message.** Readers look at figures first. Draw them from real instances and results, aim for about one per page, make the text legible at print size, and discuss every figure in the text. Prefer rich visualization to a larger number of findings: a paper with fewer findings, each shown, is stronger than one with many findings in prose. Pair the quantitative results with qualitative analysis, real examples of what the systems wrote or said that show the behavior behind a number.

**7. Write for two skeptical reviewers.** Before anyone else reads it, read the whole paper, not only the abstract and introduction, as each of two reviewers:
- **The doubter**, like a lawyer, questions every claim. Convince them with strong evidence and tight logic: the right controls, enough conditions, numbers for every claim, no step left implicit.
- **The cynic** is bored by everything and asks "so what?" Convince them with intellectual curiosity (a result they would not have predicted) or with harm (if X is not done, Y is harmed).

If a result sounds obvious, ask what the reader would have predicted. State the part of the comparison that challenges that prediction. If the evidence cannot distinguish the explanations, narrow the claim or identify the missing comparison. Get real reviews early and often (`research` skill, 1.7).

# Part 2. Applying the principles

## Start here

1. Read the author's latest text and any approved example. Identify what the reader knows after each paragraph. Preserve deliberate choices of order, emphasis and terminology. When asked for a critique, distinguish grammar from a change in the scientific claim. Explain what the author's version gets across before proposing edits.
2. Before drafting the abstract or introduction, write down the strongest one or two answers per RQ in plain language. For each, record what varied, what stayed fixed, the measured behavior, the denominator and the strongest exception. Check the underlying results across settings and models. Keep these working notes out of the paper.
3. **Read the headlines as a list.** Extract them verbatim, without supporting prose. Can a new reader tell what changed and what happened on first reading? Hide dataset names, condition labels and the objects specific to the example. If the claim disappears, name the scientific distinction. If several properties differ, report the observed scope in the supporting prose and avoid attributing the effect to one of them.
4. **Hide the appendix.** Can the reader assess each main claim from the main paper alone? Keep the essential setup, comparison, evidence and qualifications there. Point to the appendix for a specific additional analysis or detail.

## Read the relevant guidance

- For an abstract, introduction, related work or conclusion, read [Framing the paper](references/framing.md). Use it also when changing headline findings.
- For datasets, methods or results, read [Design and evidence](references/evidence.md).
- For figures, tables, citations and BibTeX, read [Figures and sources](references/figures-and-sources.md).
- For sentence edits, terminology changes or an audit of the prose, read [Language and terminology](references/language.md).
- For a full revision, read all four. Before returning a PDF, apply the page checks below. The author's project and venue instructions take precedence over defaults.

## Working with the user
- For a major rewrite, discuss how to strengthen it and apply the version the user picks. If the user has delegated the rewrite, proceed within that scope. Preserve approved text unless the user reopens it or the evidence changes.
- When the user questions a claim or offers a reading of the results, check it against the numbers first and answer with them. Say so when the data supports their reading only in part; don't reword the paper to fit a reading the data does not carry.
- When the user asks for an opinion on framing, give one, then make the change if you agree, and say what in the paper still differs from their wording and why.
- Write succinctly from the start, but don't trim to fit the page limit until the paper is nearly final. When the author wants to choose the cuts, offer alternatives with the space each saves and apply the approved cuts. When they delegate these choices, make and report them.
- In educational mode (see the `research` skill), the student must be able to stand by every sentence: leave phrasing decisions to them, and for the sentences that carry the paper (the gap, the claims, the take-home message) offer alternatives rather than settling the wording.

## Final reading

Read the abstract, the last paragraph of the introduction, the results headings and the conclusion in sequence. Check that the same claims keep the same strength. Read the first two on their own as well. Can a reader explain the gap and the answer to every RQ? Search for competing terms in the rendered paper, figures, captions, tables and appendix. Check that the conclusion draws a specific implication from the results.

## Page limit
- Before sending a PDF, remove short last lines: no paragraph, caption or run-in heading in the main text may end in a line of only a few words. Reword until it ends on a fuller line, in figures' wrapped text as well, then recheck the page boundary.
- Once the paper is at the limit, check after every build where the main text ends (a script over the PDF, not by eye), and that Figure 1 is still on the first page.
- An edit that adds lines needs a matching trim. Look first for paragraphs that end on a very short line; tightening one phrase there recovers a whole line without losing content. A whole sentence or table that has to move goes to the appendix with one sentence left behind.

- Look at every rendered page in addition to checking line lengths. Inspect stretched gaps between paragraphs or around floats, stray headings, and fragments at column breaks. Reflow prose, group related material or adjust float placement within the template. Rebuild and inspect adjacent pages too.
- Use the available space for substance. Move back evidence needed to assess a headline before adding secondary results. Check what counts toward this venue's limit, including Limitations. Avoid padding or changing template spacing.
- Report which cuts removed content and where it went.

## Anonymity and self-reference
- Never refer to the authors' earlier papers as "we", "our previous study" or "our own analysis". Cite them in the third person ("Amonkar et al. (2026) found..."), in every section.
- Before any submission build, check the author block and the style option (for example `review` vs `preprint` in the ACL style). While drafting, keep whatever mode the user chose.

## Before submission
Finalize the paper with the venue's submission requirements in mind, not as an afterthought.
The procedure and the rules of each venue (format, checklist, desk-rejection criteria, archives, the form) are in the `submission-prep` skill; the points below are what concerns the paper's text.
- **Appendix sweep:** check that the appendix is current and accurate, that every main-text pointer goes to the right appendix, and what is missing. After content has moved between the main text and the appendix: the main text cites each appendix it relies on; nothing is said to be "in the main text", "below" or "in the appendix" that is no longer there; moved paragraphs read in their new place; no count appears twice. Bring Limitations up to date, and keep new results out of it (a result stated only in Limitations is a desk-rejection ground at ARR).
- **Desk-rejection screen:** go through the venue's own criteria (for ARR, the area chairs' checklist: scope, page size, length, Limitations, readable and hidden text, anonymity of paper and archives, citations, checklist answers). Confirm with the arXiv API that every cited arXiv id resolves to the cited title. Reword sentences that read as an undocumented setup ("no exact record was kept"). Ask the user about concurrent related submissions.
- **AI-use disclosure:** it must describe the real scope of use (design, code, analysis, drafting), in the paper and in the form; venues reject for misrepresentation. The wording is the user's to confirm.
- **Changing venue:** read the new venue's rules before reformatting: what counts toward the page limit (Limitations counts at ICML, not at ARR), which sections are required, caption placement, font rules, how software and data are uploaded. Keep the other venue's version of the source.
- **Critical-reviewer pass:** read the whole paper as a critical reviewer, list the weaknesses ranked by severity, and fix the ones the user picks. Ask before writing any claim about the authors' own process (for example, when a hypothesis was stated).
- **ARR Responsible NLP checklist:** answer every item with a pointer to a section. Add what the paper lacks, usually an Ethical Considerations section (risks, data, annotators, AI-assistant use) and appendix paragraphs on artifacts and licenses and on software and compute. Save the answers in the paper repo for filling in the submission form.
- **Anonymized code archive:** build it with a script that replaces identifying paths and names and fails if any identifying string remains (username, home path, repository URL, lab name). Build it right before submission, and check that the paper source compiles on its own from its zip.
- **Stale artifacts:** after any later change to the paper, the PDF copy, source zip, HTML or text versions and the code archive in the submission folder are out of date; say which were refreshed and which were not.
- **Code link:** the preprint points to the public code repository. Confirm it is actually public and contains no secrets (API keys, `.env`) before release; keep it anonymous for review.

## Preprints and sharing
- On request, provide a PDF that rebuilds on demand for inspection, or an Overleaf zip of the source. Before overwriting an Overleaf project, check its History for edits made there.
- arXiv package: strip comments, include the `.bbl`, and check the processed page count against the local build.
- On arXiv, go through every step up to the final Submit, then stop so the user can check. Click Submit only when the user says to.
