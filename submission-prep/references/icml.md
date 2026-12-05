# ICML

Rules as read on **2026-12-04** from the ICML 2027 Call for Papers, Author Instructions, the policy on generative AI by authors and the contribution-types page. No paper of ours has gone through this guide to submission yet; treat it as a starting point and re-read the live pages (https://icml.cc/Conferences/<year>/CallForPapers and `/AuthorInstructions`). ICML announces process updates close to the deadline.

## Format
- **Style:** the year's official kit (`icml<year>.sty`, `icml<year>.bst`), LaTeX only, submission mode (anonymous, line numbers). Table captions go above tables, figure captions below. No Type 3 fonts (matplotlib: `pdf.fonttype = 42`).
- **Length:** 8 pages of main body in one PDF; one extra page for the final version. **Everything before the references counts except the Impact Statement and the AI Disclosure Statement**, so a Limitations section counts toward the 8 pages. A body over the limit is rejected automatically. References and appendices are unlimited and in the same PDF (limit 50 MB).
- **Required unnumbered sections before the references:** an Impact Statement and an AI Disclosure Statement. Neither counts toward the limit.

## Anonymity and other submissions
- Double-blind: third-person self-citation, no acknowledgements, no links to non-anonymous repositories. Preprints are allowed but must not be advertised as ICML submissions.
- No dual submission; concurrent ICML submissions with overlapping authors are treated as prior work for each other.

## AI disclosure
- Disclose every substantive use: ideation, design, code, data analysis, literature synthesis, substantial drafting; say how the outputs were verified. Routine editing needs no disclosure.
- When a model is part of the method (labelling, judging), describe it in the paper as well.
- Failing to disclose, or misrepresenting the use, can lead to desk rejection. The wording is the user's to confirm.

## Supplementary material
- Code or data as a zip (or a link to an anonymous repository on a frozen branch, given in a text file inside a zip). Anonymize: no author names, no license files.
- Same deadline as the paper. Reviewers need not read it.

## Submission form and process
- **Contribution type** (exactly one): General; Theory; Application-driven; Concept and Feasibility; Negative Results; Datasets, Evaluations and Benchmarks; Position paper. An empirical study that audits systems fits "Datasets, Evaluations and Benchmarks".
- **Dates:** an abstract deadline (title, abstract and the full author list, which is then frozen) about a week before the paper deadline. No extensions.
- **Reciprocal reviewing and quotas:** each submission names one author as reciprocal reviewer (at most 6 submissions per reviewer); at most 20 submissions per author; authors with 3 or more submissions serve on the program committee. Authors with several submissions rank their own papers.
- All authors need OpenReview profiles well before the deadline.
- Two-stage review: an area chair may reject in the first stage with a short justification.
- For accepted papers: a lay summary and, in the final version, a conflict-of-interest paragraph.
- There is no reproducibility checklist in the pages read.

## What only the user can do
The author list, the reciprocal reviewer, the self-ranking, the contribution type, confirming the AI Disclosure Statement, and the upload.
