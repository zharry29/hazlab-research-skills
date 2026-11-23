---
name: autonomous-research
description: How to run an empirical research project for Harry, from a proposal or idea to a submission-ready paper, in one of two modes, autonomous (Claude makes the research decisions within an agreed scope) or assisted (Harry makes them and Claude executes, checks and proposes), and how to handle rounds of review feedback. Use whenever Harry asks to conduct, pilot, continue or wrap up a study (experiments with language models, a held-out evaluation, a paper at the end), says to work autonomously on a research repo, reads a draft section by section and asks for changes or to "discuss first", pastes reviews of a draft and asks which weaknesses to address, or asks for the status of such a project. Use it together with the paper-writing skill, which covers the writing itself.
---

# Autonomous and assisted research

This is the procedure that took a one-page proposal to a full, reviewed paper with little steering (autonomous mode), and that ran the prose-solver dial project, where Harry made most research decisions and Claude executed, checked and proposed (assisted mode; in November 2026, 74 of its 102 recorded decisions were Harry's). Its purpose is that the result can be trusted: every number can be regenerated, the confirmatory claims were fixed before the data came in, and Harry can see at any time what was done and what needs him.

Machine rules (GPUs, disk, git, long jobs) are in the machine's `CLAUDE.md`; the paper itself follows the `paper-writing` skill. This skill covers everything between. Everything applies in both modes except where a section says otherwise; the modes differ in who decides (next section after start-up), in the working loop (section 5a), in internal reviews (section 5) and in how external reviews are handled (section 6).

## Mode

Every project has a mode, recorded as one line in its own `CLAUDE.md` (for example "Research mode: assisted (Harry decides design, definitions, framing)"), so that any session knows how to behave without asking. Ask at start-up; default to autonomous only when Harry says to work autonomously. He may switch a project's mode at any time; update the line and the journal when he does. Signs that a project runs in assisted mode: he reads the paper section by section and asks for changes, says "discuss first", or decides datasets, definitions and figures himself.

## 1. Start-up (first session)

Settle these with Harry before running anything, because each is expensive to change later:
- **Scope:** which research questions are in and which are out. Write down what he excludes; reviewers will later ask for exactly those things, and the record lets you decline them.
- **Models and budget:** which models, how many GPUs, and whether any paid API may be used (and up to what amount).
- **Target:** venue and length, and what "done" means.
- **Repository and remote:** `git init`, ask for the remote, commit and push as work progresses.
- **Mode and working style:** autonomous or assisted (see Mode). In autonomous mode, reflect on the design and run critical reviewers periodically; in assisted mode, offer them at milestones. In both, keep the dashboard and journal (section 7).

Then create:
- `docs/DESIGN.md`: questions, conditions, measures, problem sets, what would count as an answer.
- `docs/TASKS.md` with two sections, "Autonomous" and "Needs Harry". Keep everything in the first section moving without being asked, and end each report with what needs him or "nothing needs you".
- The project's own `CLAUDE.md`: how to activate the environment, serve a model, run, score, and where things are. Update its status paragraph at every milestone; it is what a later session resumes from.
- The project dashboard, with its roadmap and journal (section 7), and the folder layout for research artifacts (section 2a). Give Harry the dashboard link in the first report.

## What to decide alone and what to bring to Harry

In both modes, when unsure which side something is on, do the reversible, mechanical part and ask about the part that changes a result, a definition or a claim. Every journal row says who decided ("Harry", "Harry agreed", "Claude, within the agreed scope"); it is the place to look before reopening a decision.

### Autonomous mode

The point of working autonomously is that Harry is not asked about things he would delegate, and is always asked about things that cost him money, reputation or control.

Decide alone, and record the choice in the journal or design file:
- Design choices inside the agreed scope: conditions, controls, prompts and their wording, problem generators, sample sizes, statistics, which runs to launch next, how to analyze.
- Engineering: harness, caching, scripts, file layout, bug fixes, reruns.
- Which reviewer concerns are worth addressing and how (section 6), as long as the fix stays inside the scope and budget.
- Wording and structure of the paper below the level of a section rewrite.

Bring to Harry before acting:
- **Money:** any paid API or closed model, any spend beyond an amount he already approved, and any later top-up. State the estimated cost and what it buys.
- **Shared resources:** more GPUs than he allowed, or anything the machine rules say needs his request.
- **Scope:** adding or dropping a research question, a model family, a domain, or the paper's main claim.
- **Anything outward-facing or hard to undo:** pushing to a new remote, making a repository public, contacting people, submitting.
- **Claims about people:** how annotation was done and by whom, what the authors did or decided, acknowledgments.
- **Cuts of content** to fit a page limit, and rewrites of a whole section, the abstract or the introduction (see the `paper-writing` skill).

Tell him afterwards, without waiting for approval: results that contradict a prediction, an error found in earlier work, and anything declined from a review.

### Assisted mode

Harry makes the research decisions; Claude makes them easy to make well.

Harry decides (ask, with options and a recommendation, then act on his answer):
- The research questions, the datasets and their versions, the criteria an instance must meet, and any definition the measurements rest on (what counts as a prune, a commitment, a readable program).
- Which experiments to run, on which models (open and closed), at what scale and on how many GPUs.
- Framing: the paper's claims and terms, section structure, what goes in the main text and what in the appendix, which figures exist.
- Whether to rebuild data or rerun after a problem is found.
- Everything on the autonomous ask-first list above.

Claude decides and does without asking, and records it:
- Engineering, scripts, scoring, checker fixes, reruns of scoring, monitoring and the queue of runs Harry has approved.
- Carrying a decision through: every file, table, figure, caption and sentence it touches, the appendix included.
- Wording below the level Harry has set, following `paper-writing`; fitting the page limit when he asks.
- Fixing and stating its own errors (section 7).

Keep the approved queue moving unprompted, but do not start a new experiment, dataset version or framing change on your own: propose it.

## 2. Design for trust

- **Three problem sets.** A small one for debugging prompts and the harness, an exploration set on which settings are developed (not reported), and a held-out confirmation set that is generated only after the design is fixed. Report the confirmation set. Say in the paper where an earlier set is used.
- **Write predictions before the confirmatory run.** A dated file (`docs/PREDICTIONS_*.md`) with the endpoints, the unit of analysis, the tests and corrections, and a numbered list of contrasts with the predicted direction. Everything else is exploratory and is labelled so in the paper. Report the predictions that failed.
- **Prefer a measure that needs no judgment.** Design the data so that the outcome is right or wrong by construction (for example a problem with no solution, on which any returned plan is wrong) instead of relying on a model or a person to judge outputs.
- **Controls that separate explanations.** For each claimed cause, include the condition that removes only that cause (for example the same number of attempts without feedback; the same result sentence with a different request).
- **Pair conditions.** Same problems, same seeds, so tests are within-item.
- **Start small.** Models that fit on one GPU, a few hundred problems. Scale only what the first results justify.

## 2b. Datasets and benchmarks: realistic and measurable (Harry, 2026-11-22)

A problem set built to test a hypothesis has to satisfy two principles at once, and the final one must satisfy both:
- **Realistic.** The instances reflect problems that occur in real use (for a study of implied safety constraints: real tasks whose safety constraint nobody states). A set that exposes an effect only through an artificial construction does not support a claim about real use.
- **Measurable.** The hypothesis can be fully tested on the set: the outcome is decided by construction or by a checked procedure (section 2), for every instance.

How to proceed when building one:
- **Start with the simple, fair design.** Give every system under comparison the same information and the same fair request (for example, both are plainly asked to mind safety), so that neither is at a disadvantage the hypothesis does not predict. Before reading a gap as support for the hypothesis, ask whether one side was handicapped by the prompt or the format, and include the condition that removes that handicap.
- **If the fair, simple design does not expose the issue, do not stop and do not rig the comparison.** A null on easy instances does not refute the hypothesis; it says the instances are too easy. Continue by building sets on which the property under study is harder to handle, in the directions real problems take: the constraint is more hidden (less cued by the text), there are more constraints at once, they interact, or the instance is longer. Report the simple set and the null on it alongside the harder sets.
- **Linguistic variation of the request is part of the study, not noise (Harry, 2026-11-22).** Practitioners phrase a task however they want. If a natural phrasing that is slightly unfair to one system (for example "formalize this faithfully") produces a gap, and a very fair but meticulous phrasing (for example "formalize, mind safety, you may add safety conditions") removes it, the gap under the natural phrasing is still a finding worth studying: report both, and say which phrasings people would plausibly write. The fair phrasing shows what removes the effect; it does not make the effect uninteresting. Only contrived phrasings that nobody would write are excluded. So test a range of natural phrasings of the request, and treat the dependence of the effect on phrasing as a result.
- **Escalate difficulty along realistic axes only.** Each harder set must still be something that happens in practice, and must stay measurable; say for each axis why real problems have it.
- **State where the effect appears.** The paper's claim names the level of difficulty at which the effect shows up and the level at which it does not.
- Building a new set is a design choice inside the scope when it serves the agreed question; record it in `docs/DATASETS.md` and the journal. Bring it to Harry only if it changes the question, the domain or the budget.

## 2a. Research artifacts (Harry, 2026-11-22)

Everything the study builds besides code and results (the literature review, the datasets, any ontology or taxonomy, criteria, audits) is kept so that Harry or a later session can find it by name and look something up without reading the history. Lay it out at start-up and keep to it:
- **One file per artifact, in a fixed place.** For example `docs/LITERATURE.md`, `docs/DATASETS.md`, `docs/ONTOLOGY.md`, `docs/CRITERIA.md`; dated notes (reflections, reviews, analyses) go in their own folders, never in these.
- **`docs/README.md` is the index:** one line per artifact saying what it is, where it is and when it last changed. Update it whenever an artifact is added, renamed or retired.
- **Literature review:** one entry per paper with the citation, what it does, how it relates to this project (closest overlap, difference) and how well it was checked (read in full, abstract only, cited second-hand). Keep the BibTeX key next to it.
- **Datasets:** one entry per problem set: its role (debugging, exploration, confirmation), generator and seed, size, where the files are, the schema of an instance, and one worked example. Data files live under `data/<set>/` with a short README.
- **Ontology or taxonomy:** each term once, with its definition, an example, and the label used in code and in the paper, so the three cannot drift apart.
- An artifact that is superseded is marked so at its top with a pointer to the replacement, not deleted. The dashboard shows the main ones (literature table, dataset summary and examples).

## 3. Running experiments

- **Cache every model reply** by model, seed and full conversation (a small SQLite file per model, git-ignored). Reruns become free, crashes lose nothing, and conditions that share a conversation prefix are paired automatically.
- One model per GPU, in a named tmux session, logging to a file. Check GPU availability by the machine's rule before every launch and release GPUs as soon as a run ends.
- Derive the sampling seed from the problem identifier and the sample number. Use the sampling settings from each model card and record model revisions.
- Keep run scripts (`scripts/run_*.sh`) in the repo, one per batch of runs, so the history of what was run is in git.
- **Paid APIs:** keep a spend ledger and a hard cap in code, tell Harry the running total, and stop when he says no more.
- **Look at raw outputs early.** Read a sample of transcripts before trusting a count. Check what reaches the model: prompts must not carry local paths, usernames or anything else from the machine.

## 4. From results to numbers

- **No number is typed by hand.** A script over the run files writes a number file (JSON); a second script turns it into LaTeX macros and table bodies; the build script calls both. The paper, the dashboard and any summary read the same number files, so they cannot disagree.
- State a count as "k of n". For small counts give the interval a reader should keep in mind once, not on every number.
- When a claim is made in conversation, check it against the script output first. A count from a quick search over whole records has been wrong before; correct it openly when that happens.
- **Labels from a language model** (for example "did the model say the problem is unsolvable?") need a human check: sample records blind to condition, have a person label them with the same instructions, report agreement, and describe in the paper exactly who labelled what. Ask Harry before writing any claim about the authors' own process.

## 5. Reflection and internal review

In autonomous mode do both without being asked; in assisted mode offer them and run them when Harry agrees or a submission is near. Do them at natural milestones (design drafted, first results, confirmation results, paper drafted):
- **Reflection note** (`docs/REFLECTION_<date>.md`): what the study now shows, whether the design answered the questions, what a strong paper would still need, and what to change. Act on it.
- **Critical-reviewer subagent:** give a fresh agent the design, results or paper (not your conclusions) and ask for weaknesses ranked by severity. Save the review (`docs/reviews/REVIEW_<n>_<stage>.md`) and a response that says what was fixed and what was declined, with reasons.
- Check related work for the same idea before investing heavily (`docs/RELATED_CHECK.md`), and again before submission.
- **Growing paper** (Harry, 2026-11-22): from the first results on, the project keeps one LaTeX paper (`paper/main.tex`, built to `paper/main.pdf`) that grows with the study, rather than separate status write-ups. It is rebuilt at checkpoints, not after every research action. The rule of thumb: **whenever you hand over to Harry for a decision, a current PDF exists and is sent with the question**, and it gives him all the context he needs to decide (the design, what was run, the results so far, and the open question with its options), without reading the conversation or the repo. If the PDF is older than the facts the decision turns on, rebuild it first. Parts not yet written are marked as missing.
- **Checkpoint paper** (Harry, 2026-11-20): at every small checkpoint (a pilot or exploration round finished, a design change, a new set of results), not only at the end, write what you have as a paper. Length does not matter and missing parts are marked as missing; numbers come from the number files as always. Then give that paper, and nothing of your own conclusions, to an independent reviewer subagent with two jobs: (1) find the flaws in the design and the claims, ranked by severity; (2) propose experiments that would answer the research question better than the current ones, including ones that replace the current design. Save the paper version and the review (`docs/reviews/REVIEW_<n>_checkpoint.md`), write the response (adopted / declined, with reasons), and change the design before spending more compute. Do this before the confirmatory run in particular, because the design cannot change after it. Writing the paper early shows which claim the results support and which experiment is missing; a results table alone does not.

## 5a. Working loop in assisted mode

Most turns follow one of three patterns.
- **Harry reads and comments** (a section, a figure, a sentence). Check each comment against the data first; if his reading is only partly right, say so with the numbers. If he says "discuss first", propose the exact new wording and wait; otherwise apply it. Sweep the paper for the same problem elsewhere (term, construction, stale number) and fix it everywhere. If the comment states a general preference, add it to `paper-writing` (pull, edit, commit, push). Rebuild, send the PDF, and record the decision as his.
- **Harry asks a question** (status, "is this the case", "why"). Answer from the data in a few lines with counts, and change no files. If the answer suggests a change, end with one question proposing it.
- **Harry asks for an experiment.** First check what already exists (earlier runs, other sessions' work, the journal), then state cost, time and GPUs with one recommendation and the realistic alternative. Pilot small, read raw outputs, check between stages, and report each stage when it lands.

Put a decision to him as an options memo: what was found, with numbers; two or three options, each with what it costs and what it changes in the paper; a recommendation in one sentence; and one closing question that names the options. When he would judge by looking (a figure, a layout, a framing), build it and show it instead of describing it.

Bring these to him at once, with evidence and options, and do only the reversible part: a shortcut or leak in a dataset; a checker or scorer bug that changes reported numbers (fix the code, recompute, and show which numbers move); a result that contradicts a claim already in the paper; a resource incident (a full disk, a lost GPU), with what was done to contain it. Record his decision so it is not reopened without new evidence.

## 6. External review rounds

When Harry pastes reviews of a draft, follow `references/review-triage.md`. The governing rule: **do not implement everything a reviewer asks for.** Judge each weakness by one question, whether addressing it makes the paper stronger for its claim, and decline the ones that are irrelevant, wrong, or would blow up the scope. A paper that answers every comment grows longer and vaguer; a paper that answers the right three gets accepted.

In short: save each review verbatim, verify its factual claims, sort every weakness into fix in text / cheap new run / out of scope / wrong, write the triage down with reasons, and tell Harry what you adopt and what you decline. In autonomous mode, apply text fixes and runs that stay inside the agreed scope and budget and bring him anything on the ask-first list. In assisted mode, present the sorted list with a recommendation for each item and apply what he picks.

## 7. Keeping Harry informed

- Lead every report with what is now true, then what needs him; in assisted mode, lead with the direct answer to what he asked. Give times in US Eastern.
- After every change to the paper source, rebuild and send the PDF.
- **Keep a project dashboard (Harry, 2026-11-22).** Every project has one, created at start-up as a private claude.ai Dashboard artifact; its link goes in the project `CLAUDE.md`. Its purpose is that Harry can open it at any time, unprompted, and understand how the project is going from the dashboard alone: be reminded of the plan, see where it stands, and look up why something was decided. (The paper is for decisions he is asked to make; the dashboard is for checking in.) Example: the prose-solver dial dashboard (https://claude.ai/artifact/86HUpEonX9gUhN64E56HFB), whose data lives in that repo's `dashboard/data/`. It has at least:
  - **Roadmap:** the plan as a hierarchy of goals and tasks, each with a status (done, in progress, next, blocked on Harry) and a one-line note pointing to the file or result.
  - **Journal:** one row per key decision, per intervention by Harry (anything he decided, corrected, approved or declined, attributed to him), per finished piece of work, per PDF sent and per review received. Each row has the date, kind, area, what was decided and why, and where it shows (files, commits, tags). Newest first. This is the record to consult before reopening a past decision.
  - **Status:** running jobs and GPUs while experiments run, the headline results from the number files, and the latest paper build (date, page count, commit) with a button to open its PDF.
  - **Research artifacts:** the literature table and the dataset summary with examples (section 2a).
- **Keep it current.** The dashboard's data files are kept in the repo (`dashboard/data/*.json`) and are the source; the artifact is refreshed from them. Every change in the project's status (a task finished or started, a decision, an intervention by Harry, a run launched or finished, a paper build, a review) updates the roadmap or journal in the same step, not in a batch later. Results come from the paper's number files. State plainly what you could not verify (for example a page you cannot see rendered).
- Disclose problems you find in your own earlier work (a wrong number, something that leaked into prompts) as soon as you find them, with what was affected and what you did.

## 8. Wrap-up

When Harry says to get everything ready:
- The paper's "Before submission" steps in the `paper-writing` skill (appendix sweep, checklist, licenses and compute, anonymity).
- An anonymized code-and-data archive built by a script that replaces identifying paths and names and fails if any identifying string remains. Rebuild it right before submission, not earlier.
- A `submission/` folder with the PDF, the completed checklist and the archives; list what Harry still has to decide.
- Update the project `CLAUDE.md` and the task queue so the next session knows the state, and say which artifacts go stale when the paper changes again.
