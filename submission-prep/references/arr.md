# ACL Rolling Review (ARR)

Rules as read on **2026-12-04** (reread 2026-12-05, differences marked) from the ARR call for papers, the dates page, the Responsible NLP checklist page and the checklist that area chairs fill for desk rejection (October 2026 cycle). ARR serves ACL, EMNLP, NAACL, EACL, AACL and COLING: a paper is reviewed in an ARR cycle and later committed to a venue.

Read the live pages before relying on this file, and correct it when they differ:
- Call for papers: https://aclrollingreview.org/cfp
- Dates and venues: https://aclrollingreview.org/dates (the page may give only a month; the venue's own site may give the day)
- Responsible NLP checklist: https://aclrollingreview.org/responsibleNLPresearch/
- Reviewer guidelines, with the desk-rejection section: https://aclrollingreview.org/reviewerguidelines
- Submission site: OpenReview

## 1. Format

| Item | Rule |
|---|---|
| Template | The official ACL style, unmodified, in `review` mode (`\usepackage[review]{acl}`): line numbers, "Anonymous ACL submission". No other venue's template. |
| Paper size | A4 (595 x 842 pt). |
| Length | Long paper: up to 8 pages of content. Short paper: up to 4. Over the limit means desk rejection. |
| Not counted | Limitations, an optional Ethical Considerations section, references, appendices. They come after the Conclusion. |
| Limitations | Required, titled "Limitations", after the Conclusion and before the references. Missing means desk rejection. It may not introduce new methods, analysis or results. |
| Ethical Considerations | Optional, recommended title "Ethical considerations", at the end of the paper. |
| Appendices | After the references, in the same PDF. Reviewers need not read them: anything needed to assess the claims belongs in the main text, and moving key material out to save pages can itself be a ground for rejection. |
| Readability | Text must be readable in print. Tiny figure text is a ground only when egregious. |

In practice: the main text should end on the last line of the last allowed page with Limitations starting the next page, checked with a script over the PDF.

## 2. Anonymity

- No author names or affiliations; no acknowledgements; PDF metadata without names.
- Cite your own earlier work in the third person ("Smith (1991) showed"), never "we previously showed".
- Do not refer to documents reviewers cannot see.
- Links: no personal or lab repositories, no services that can track downloads (Dropbox, Google Drive). An anonymized repository (for example anonymous.4open.science) is allowed.
- Supplementary archives must be anonymous too.
- Preprints: there is no anonymity period. The form asks for the preprint status; choosing "no non-anonymous preprint" is binding until the meta-reviews are out.

## 3. Originality and other submissions

- The work must be original and unpublished; no overlap in stated contributions with other papers; reused text at most 10% of tokens.
- **Concurrent related submissions with overlapping authors** must cite each other and discuss the difference in Related Work. Cite as "Anonymous (2026). Paper title. Under review." and upload anonymized copies in the form's "concurrent submissions" field. Violations may be desk rejected (thin slicing).
- No submission elsewhere while under ARR review, and none that is under review elsewhere.
- Papers that appeared less than 3 months before the deadline are contemporaneous: cite them where known, but detailed comparison is not required. Cite the refereed version of a preprint where one exists.
- **Resubmission:** link the previous submission (otherwise desk rejection, even if the earlier version was itself desk rejected) and attach an explanation of revisions that answers the reviews point by point. A meta-review score of 1.5 bars the next cycle; a score of 1 bars resubmission for good.

## 4. Service and profiles (in force since October 2026)

- Review is guaranteed only if the submission names a **qualified service contributor** (reviewer, area chair or senior role), usually an author. Other submissions go into a lottery, and those not drawn are desk rejected.
- One person can be the contributor for at most 2 submissions. The contributor vouches that the paper is ready for a top-tier venue and must complete a **registration form within 48 hours after the deadline** (the link appears in their console after submission).
- Caps: at most 20 submissions per author and 5 as first or joint first author.
- **Every author and contributor needs an accurate OpenReview profile:** affiliation history, career status, emails, ORCID and, where they exist, DBLP and ACL Anthology links. Incomplete profiles lead to desk rejection.
- The author list cannot change after the deadline.
- As read on 2026-12-05: the submitting author needs a complete profile by the deadline; the other authors have one week after it.

All of this is the user's to do. Remind them early: profiles and the registration form are easy to miss.

## 5. AI assistance

- A generative model cannot be an author. Use for writing or coding, and its scope, must be disclosed in the Responsible NLP checklist (item E1); details go in the paper (in a review version, the Ethical Considerations section; acknowledgements only in the final version) and may go in the code's README.
- The ACL policy distinguishes language polishing and short-form input (no disclosure needed), literature search, low-novelty text, new ideas, and new ideas plus new text. Everything beyond polishing is disclosed.
- Authors are responsible for the correctness of methods, results and writing, and for checking for plagiarism.
- Text aimed at machine readers (prompt injection) is a ground for desk rejection.
- The disclosure must match the real scope of use; a checklist that understates it is "incorrect or misleading" and can be desk rejected. The wording is the user's to confirm.

## 6. Responsible NLP checklist

Completed in the submission form (the dates page, as read on 2026-12-05, says it is now a separate form due at the latest 48 hours after the deadline; check the form). For each item: Yes with the section(s) where the information is, or No or N/A with a justification. A checklist that is incomplete, incorrect or misleading can lead to desk rejection, and checklists of accepted papers are published. Keep the answers in the repo (for example `paper/ARR_CHECKLIST.md`).

| Item | Question | Where it usually lives |
|---|---|---|
| A1 | Limitations described? | Limitations |
| A2 | Potential risks discussed? | Ethical Considerations |
| B | Did you use or create scientific artifacts (code, data, models)? | Almost always Yes |
| B1 | Creators of used artifacts cited? | Where each model, tool and dataset is first named; versions given |
| B2 | License or terms of use discussed? | Appendix paragraph "Licenses": name the license of every artifact, read from its repository or model card; say so when none is stated |
| B3 | Use consistent with intended use; intended use of what you create? | Ethical Considerations |
| B4 | Data checked for personal or offensive content? | Data section or Ethical Considerations (synthetic data: say so) |
| B5 | Documentation of artifacts? | Data section and appendix |
| B6 | Statistics of the data (sizes, splits)? | Data section |
| C | Did you run computational experiments? | Yes whenever models are trained or evaluated |
| C1 | Model sizes, compute budget (GPU-hours), infrastructure? | Appendix paragraphs "Settings" and "Compute" |
| C2 | Experimental setup and hyperparameters? | Appendix "Settings" (sampling parameters, limits, seeds; say when there was no search) |
| C3 | Descriptive statistics (intervals, number of runs)? | Where the statistics are defined, and with each result |
| C4 | Existing packages with versions and settings? | Appendix "Settings" |
| D | Human annotators or participants? | Yes if anyone labelled anything |
| D1 | Full instructions reported? | Appendix, and the instruction text in the supplementary material |
| D2 | Recruitment and payment? | Ethical Considerations (for example "two students who volunteered and were not paid") |
| D3 | Consent of people whose data is used? | N/A when only labels are collected |
| D4 | Ethics board approval or exemption? | N/A without human subjects; otherwise state it |
| D5 | Annotator demographics? | State, or N/A with the reason |
| E | AI assistants used in research, coding or writing? | |
| E1 | Use described? | Ethical Considerations; the form also takes the elaboration directly |

Answers that area chairs have flagged as wrong:
- C answered No when the paper trains or evaluates models; C2 or C3 answered N/A despite experiments.
- B2, B5 or B6 answered N/A when the paper creates and releases a dataset or benchmark.
- E1 answered Yes while the elaboration says the paper has no disclosure.
- An elaboration copied from another item.

What a paper usually lacks before this step: an Ethical Considerations section (risks, data, annotators, AI use), a license paragraph, a compute paragraph with GPU-hours, and package versions. Add them; do not answer Yes without a section to point to.

## 7. Desk-rejection criteria (what the area chair checks)

Screen your own paper against each line before submitting.

| Criterion | What triggers it | How to check |
|---|---|---|
| Scope | The primary contribution is not to NLP. Translation from natural language into code or a formal language is in scope. Purely synthetic evaluation is in scope but invites a low score. | Read the abstract as a chair would. |
| Overall level too low | Obvious cases only: not ready for serious review, AI-generated filler, a paper that admits it does not know its own setup ("not fully documented", "records do not isolate the reason"), implausibly regular numbers, baselines below their own backbones without explanation, single runs with tiny gains. | Search for such sentences; make sure every number comes from a script. |
| Formatting | Not A4; over 8 (or 4) pages of content; no Limitations section, or one with new results; unreadable text. | `scripts/screen_pdf.py`; read Limitations for any number that appears nowhere else. |
| Anonymity | Non-anonymous links, first-person self-citation, acknowledgements, names in the PDF or the archives. | `scripts/screen_pdf.py --strings ...`; the archive script's scan; read every self-citation. |
| Fabricated or misattributed citations | A reference that does not exist, or one that does not support the claim it is cited for. | `scripts/check_arxiv_refs.py`; read the abstract of every paper cited for a specific point. |
| Thin slicing | Undisclosed concurrent submissions on a closely related topic. | Ask the user. |
| Responsible checklist | Clearly wrong, incomplete or misleading answers (section 6). | Re-read the answers against the final PDF. |
| Prompt injection | Hidden text or text addressed to AI reviewers. | `scripts/screen_pdf.py` (text under 3 pt, the words "ignore", "reviewer"). |
| Resubmission | No link to the previous version, or revision notes that do not answer the reviews. | Section 3. |
| Service and profiles | No registered service contributor (lottery), incomplete OpenReview profiles. | Section 4; the user's task. |

Ethics review is separate: a paper is flagged only for serious ethical issues.

## 8. Supplementary material

- Software as one `.zip` or `.tgz`, data as a separate one. Both anonymous.
- A link to an anonymized repository is allowed; links to cloud drives are not.
- Check the upload size limit on the form; keep a small data archive without bulky run records as a fallback, and say in its README what is left out.
- Do not put the paper, reviews, notes, logs or the conversation history into the archives.

## 9. Submission form

Prepare these in one file (for example `submission/ARR_SUBMISSION.md`) so the user can paste them:
- Title, abstract, paper type (long or short), languages studied.
- **Research area** (one track). Tracks as of this reading: Clinical and Biomedical Applications; Computational Social Science and Cultural Analytics; Dialogue and Interactive Systems; Discourse and Pragmatics; Efficient Methods for NLP; Ethics, Bias, and Fairness; Generation; Human-Centered NLP and Human-AI Interaction; Information Extraction; Information Retrieval and Text Mining; Interpretability and Analysis of Models for NLP; Language Diversity and NLP for Low-resourced Languages; Language Modeling; Linguistic Theories, Cognitive Modeling, and Psycholinguistics; Machine Learning for NLP; Machine Translation; Multilingualism and Cross-Lingual NLP; Multimodality and Language Grounding to Vision, Robotics and Beyond; NLP and Code Models; NLP and Symbolic Reasoning; NLP Applications; Phonology, Morphology, and Word Segmentation; Question Answering; Resources and Evaluation; Semantics: Lexical and Sentence-Level; Sentiment Analysis, Stylistic Analysis, and Argument Mining; Speech Recognition, Text-to-Speech and Spoken Language Understanding; Summarization; Syntax: Tagging, Chunking and Parsing; theme tracks of the venues. "Interpretability and Analysis" is for behavioral and mechanistic interpretation work; a study of formalizers and solvers fits "NLP and Symbolic Reasoning" (Harry, 2026-12-04).
- **Contribution types** (one or more): approaches to low-resource settings; approaches to low-compute settings (efficiency); data resources; data analysis; model analysis and interpretability; NLP engineering experiment; publicly available software and/or pre-trained models; position papers; reproduction study; surveys; theory.
- Authors (fixed at the deadline), the service contributor, preprint status, previous submission link if any, concurrent submissions if any.
- The checklist answers, the software archive and the data archive.

## 10. What only the user can do

1. Confirm the AI-use disclosure and any statement about annotators.
2. Set the author list; make sure every author's OpenReview profile is complete.
3. Name the service contributor and file the registration form within 48 hours after the deadline.
4. Choose the preprint status; disclose concurrent related submissions.
5. Confirm the track and contribution types.
6. Upload.
