---
name: research
description: How to do empirical NLP research that gets published, and how to run such a project with Claude, from a proposal or idea to a submission-ready paper, in one of three modes, autonomous (Claude makes the research decisions within an agreed scope), assisted (the user makes them and Claude executes, checks and proposes) or educational (a student makes every research decision and Claude codes, checks and prompts discussion), and how to handle rounds of review feedback. Use whenever Harry or a student asks to conduct, pilot, continue or wrap up a study (experiments with language models, a held-out evaluation, a paper at the end), says to work autonomously on a research repo, reads a draft section by section and asks for changes or to "discuss first", pastes reviews of a draft and asks which weaknesses to address, asks for the status of such a project, or asks what makes a research project or paper good. Use it together with the paper-writing skill, which covers the writing itself.
---

# Research: what to aim for, and how to run a project

This skill is read by two audiences. **Part 1** is for everyone, students and agents alike: what a publishable result is, when a project is done, and how to design, judge, review and organize a study so that its results can be trusted. **Part 2** says who makes which decisions in each mode. **Part 3** is the operating procedure for the agent only (a student's agent may use it too). How to write the paper is in the `paper-writing` skill; how to find ideas and survey the literature is in the `ideation-and-literature` skill.

# Part 1. Doing research (for students and agents)

## 1.1 What a publishable paper is (Harry's guide, December 2025)

Most of science is communication; only a small part is innovation. A brand-new idea that is also generally useful is rare, and that is fine: trying is fun, and science is mainly about documenting and sharing the *details* around an idea, not the idea itself. Publication, gatekept by reviewers and area chairs, is how that is done.

**What novelty means.** A paper must be novel in what it establishes: a question answered that had not been answered, under conditions not studied before, with evidence no one had. That kind of novelty is required, and it is far more available than it looks. What need not be new is the topic or the method. The common mistake is to find that a paper already "studied unsolvability" and conclude that nothing is left, because anything more would not be groundbreaking. Instead, examine how thoroughly that problem was studied: which models, datasets, domains and prompt wordings it covered; which questions it answered and which it left open; whether its findings would hold outside its setting; which peripheral questions (1.2) nobody asked. A topic that has been touched is rarely a topic that has been exhausted. The reverse check matters as much: if the same question has already been answered thoroughly under the same conditions, repeating it adds nothing.

NLP is an empirical science. A meaningful, typical publication minimally provides an **empirical proof of the limit of a method**. Each part of that phrase maps onto how a project is run (1.2):
- **Empirical proof → the finding that answers a research question.** Benchmark results, positive or negative, are imperative; arguments, even theoretical proofs, matter much less. Talk with numbers, not words, in the analysis too. A paper with inconsistent results or a limited evaluation (few domains, datasets, models or metrics) leaves the reader unconvinced.
- **Limit → the conditions.** Every method works in some cases and not in others, to different extents. The paper answers *when* and *how much*, clearly and systematically, and shows both strengths and weaknesses: a paper that shows only strengths leaves the reader asking where the limit is, and one that shows only weaknesses leaves them asking what the use is.
- **Method → the subject of study.** Any method, as long as it has not been studied the way you study it. The method itself need not be new, and often cannot be: a method usually works because the alternatives have been tried and failed. It can be A', A+B or A&B. How fancy or hard to think of a method is does not count in its favor, and often counts against it.

We discourage research whose contribution is a variant of a method with an x% gain on a known benchmark and nothing else of significance.

**Find a nail, not a hammer (Harry, 2026-12-03, after Noah Smith).** Too many machine learning researchers build ever fancier hammers and then look for nails to hit with them. Put the attention on the nail: a problem that people want solved and that nobody has solved. Once you have one, any hammer that drives it in will do, however ugly or unwieldy. Cassie's papers propose no method at all: each shows that every existing method fails on a new kind of problem, and they score 3.5, 3.5 and 4 even though reviewers ask where the method is. So the novelty that counts is in the problem, not the method. Being the first to apply a method to a benchmark is not novelty in itself: nobody cares about a strangely shaped new knife that cuts fruit as well as the old one.
- **A solved problem needs a good reason to be solved again.** A problem counts as solved once a paper reports about 95% on its data. A new method for it is worth a paper only if it is better, or clearly more general, efficient or elegant, and in machine learning anything but "better" is very hard to show. The exception is a hammer that fits all sizes: one method that handles many problems that used to need different methods (say, 20 solved planning tasks at once). That is worth doing, but it is usually too large for a PhD project.
- **Avoid half-solved problems.** When someone already claims part of the solution, you are held to solving it fully or elegantly, and every comparison constrains you. Aim instead at the hardest problems nobody has a handle on: there any method is allowed and any step forward is a good first step, so the paper is easier to publish.

Set empirical proof as the goal before the project starts, track it, and confirm it before submitting. Beyond this minimum, a good paper has a plus or two: a trendy task, a clean formulation, a novel method, an insightful message. In sum, **a paper is published when it is thorough**: its novelty lies in what it establishes, not in how new its idea sounds.

## 1.2 A project is done when its research questions are answered (Harry, 2026-11-23)

A project is done, successfully, when it **thoroughly answers one or more research questions under acceptable conditions.** Everything in the study and the paper is organized around the research questions (RQs); anything that does not help answer one has no place in the paper. Running example: *"What does an LLM formalizer do when given an unsolvable problem?"*

**The finding.**
- An acceptable answer is a clear behavior, for example "it does not comment on solvability and returns a correct formalization", or "it solves the problem first, decides it is unsolvable, and refuses to formalize".
- The finding must **hold across a range of reasonable conditions**, or under conditions the paper pins down. A behavior that appears only occasionally, with no account of when, is not a finding; once the conditions under which it appears are established, it is one (that is the limit of 1.1).
- The finding must be **interesting or surprising to some group of researchers or practitioners. Name them** (in `docs/DESIGN.md`, and let them shape the framing). For the example RQ: Pete Clark, who is intrigued by how LLMs tackle complex problems; the FAA and NASA, who need to know when a requested schedule is impossible so that their aircraft stay safe; and the authors of the many earlier papers on unsolvable and unanswerable questions. An interesting RQ is generally enough for its answer to be interesting.
- Support every answer with both **quantitative** evidence (how many, how often) and **qualitative** evidence (real examples).

**The conditions.** The conditions under which the RQ is studied must be reasonable and thorough, following the benchmark principles in 1.4 (realistic and measurable). To conclude "it does not comment on solvability", the study needs a few models, a few datasets, a few domains, a few wordings of the prompt, and so on. Present your best effort to emulate the real world. As a default for models: **three state-of-the-art open models for the full experiments, and one frontier closed model for the experiments that need it** (the headline results), which costs money and needs approval (Part 2).

**The peripheral questions.** Answering the main RQ is not the end. You are obliged to analyze the smaller questions around it, for example:
- Why does the model behave this way, mechanically? (Often hard to study.)
- Would it still do this if a condition were changed?
- What other behaviors co-occur with the one studied?

This is how research expands and connects to other work, and it takes real creativity. It often produces new RQs that turn out more interesting or impactful than the original; record them and bring them up.

## 1.3 Design for rigor and efficiency

**Roll out gradually and watch along the way.** Build datasets and run experiments in stages, from small to large, and look at what each stage shows before committing to the next. Research is volatile: an early stage may change the question, the data or the measure, and the design should leave room for that rather than fix everything up front. One concrete form of this:
- **Three problem sets.** A small one for debugging prompts and the harness, an exploration set on which settings are developed (not reported), and a held-out confirmation set that is generated only after the design is fixed. Report the confirmation set. Say in the paper where an earlier set is used.
- **Start small.** Models that fit on one GPU, a few hundred problems. Scale only what the first results justify.
- **Look at raw outputs early.** Read a sample of transcripts before trusting a count.
- **When the goal drifts, redo the literature review at once (Harry, 2026-12-03).** Few projects go straight from the first direction to a paper: a premise fails and the goal shifts (for example from making training use fewer rollouts to making the model perform better). The new goal has its own related work, often a crowded one, which a review done for the old goal, or even a month ago, does not cover. Noticing the moment to stop and rethink, and searching again right then, is a core research skill.

**Record everything cheap at run time (Harry, 2026-12-03).** Log wall-clock time, latency per component, tokens in and out and memory for every run, even when no research question needs them yet. Reviewers ask for exactly these measures (for example, "parameter count alone is too thin a proxy for cost; report latency"), and a study that did not record them has to be rerun to answer.

**Fix the expectations before the confirmation.** The RQs, what would count as an answer and the predicted outcomes are settled at the start of the project (3.1). Before the confirmatory run, write them down precisely in a dated file (`docs/PREDICTIONS_*.md`): the endpoints, the unit of analysis, the tests and corrections, and a numbered list of contrasts with the predicted direction. Everything else is exploratory and is labelled so in the paper. Report the predictions that failed.

**Make the comparison clean.**
- **Prefer a measure that needs no judgment** where one exists: design the data so that the outcome is right or wrong by construction (for example a problem with no solution, on which any returned plan is wrong). When the outcome does need judgment, judge it carefully (1.5).
- **Controls that separate explanations.** For each claimed cause, include the condition that removes only that cause (for example the same number of attempts without feedback; the same result sentence with a different request).
- **Pair conditions.** Same problems, same seeds, so tests are within-item.

## 1.4 Datasets and benchmarks: realistic and measurable (Harry, 2026-11-22)

A problem set built to test a hypothesis has to satisfy two principles at once, and the final one must satisfy both:
- **Realistic.** The instances reflect problems that occur in real use (for a study of implied safety constraints: real tasks whose safety constraint nobody states). A set that exposes an effect only through an artificial construction does not support a claim about real use.
- **Measurable.** The hypothesis can be fully tested on the set: the outcome is decided by construction or by a checked procedure (1.3, 1.5), for every instance.

How to proceed when building one:
- **Start with the simple, fair design.** Give every system under comparison the same information and the same fair request (for example, both are plainly asked to mind safety), so that neither is at a disadvantage the hypothesis does not predict. Before reading a gap as support for the hypothesis, ask whether one side was handicapped by the prompt or the format, and include the condition that removes that handicap.
- **If the fair, simple design does not expose the issue, do not stop and do not rig the comparison.** A null on easy instances does not refute the hypothesis; it says the instances are too easy. Continue by building sets on which the property under study is harder to handle, in the directions real problems take: the constraint is more hidden (less cued by the text), there are more constraints at once, they interact, or the instance is longer. Report the simple set and the null on it alongside the harder sets.
- **Linguistic variation of the request is part of the study, not noise (Harry, 2026-11-22).** Practitioners phrase a task however they want. If a natural phrasing that is slightly unfair to one system (for example "formalize this faithfully") produces a gap, and a very fair but meticulous phrasing (for example "formalize, mind safety, you may add safety conditions") removes it, the gap under the natural phrasing is still a finding worth studying: report both, and say which phrasings people would plausibly write. The fair phrasing shows what removes the effect; it does not make the effect uninteresting. Only contrived phrasings that nobody would write are excluded. So test a range of natural phrasings of the request, and treat the dependence of the effect on phrasing as a result.
- **Escalate difficulty along realistic axes only.** Each harder set must still be something that happens in practice, and must stay measurable; say for each axis why real problems have it.
- **State where the effect appears.** The paper's claim names the level of difficulty at which the effect shows up and the level at which it does not.

Who decides what a dataset must be and how it is built depends on the mode (Part 2).

## 1.5 Judging outputs with LLMs and people

Some outcomes cannot be decided by construction: whether a reasoning trace says a problem is unsolvable, whether an explanation is faithful, whether a program is readable. Such a judgment is a measurement, and is validated like one.
- **Write the instructions first.** A rubric with the labels, a definition and an example of each, and how to handle unclear cases. The same instructions go to every judge, model or person.
- **LLM judges.** Use one when the number of outputs makes labelling by hand or by script infeasible, and say so in the paper. Prefer a strong judge from a different model family than the models judged, keep it blind to the condition, and check it for known biases (answer position, length, its own family's outputs).
- **Validate against people.** Sample records blind to condition, have a person label them with the same instructions, and report agreement (for example Cohen's κ) and where the judge disagrees. A judge that does not agree well enough is not used for the claim.
- **People as judges.** Use at least two annotators on a shared sample, report agreement, and record who annotated what. Describe in the paper exactly who labelled what; an agent asks before writing any claim about the authors' own process.
- **Keep the labels as given.** Report each annotator's labels as they were made, with the agreement between annotators and with the automatic labels. Never have an annotator relabel after the disagreements are known; that is no longer an independent annotation. If the disagreement traces to an ambiguity in the instructions, say which case the instructions did not settle. With skewed labels, give raw agreement next to κ, since κ is low when one label dominates.
- **Report the judged measure with its uncertainty** and, where possible, alongside a measure that needs no judgment.

## 1.6 Trusting the code without reading all of it (Harry, 2026-11-24)

Agents now write most research code, and neither the student nor the advisor reads it line by line. Industry is moving the same way: engineers own the intent and the design, AI reviewers read the code, automated checks gate it, and people step in on the risky parts. But the evidence that AI review catches what people catch is weak, and research code fails differently: a bug in a product usually shows up as a crash or a complaint, while a bug in research code usually produces a plausible number that ends up in the paper (data leaking between splits, a scorer that counts the wrong thing, an error silently replaced by a default). So take industry's structure, and put the human checks on the measurement rather than on the code:
- **You own the specification.** Before an experiment is coded, write down what the model is given, what is varied, what is measured and exactly how a reply is scored. This is the intent the code is checked against, and it is a research decision (Part 2).
- **AI reviews every change,** in a fresh context, ideally a model from another company than the one that wrote the code, and is told to look for research bugs rather than style: data leaking between splits; conditions that are not actually paired; wrong seeds; exceptions swallowed or replaced by defaults; cache keys that merge different conditions; answers, local paths or other leaks in prompts; a scorer that disagrees with the specification.
- **Verify the measurement, not the code.** These checks catch what reading would miss:
  - **Known-answer runs:** an oracle that should score 100%, a trivial baseline that should score near 0, and planted errors the scorer must catch.
  - **Raw outputs:** read the actual prompt sent and the model's reply for a sample of instances in every condition (1.3).
  - **Invariants in code:** every instance scored exactly once, counts that add up, no empty or missing scores; the run fails when one breaks.
  - **A published number:** where a baseline from earlier work exists, reproduce its result before trusting the harness.
- **Read the few files where a bug changes the claim:** the scorer or checker, the data generator and splits, and the prompt construction. They are usually short. You should be able to explain the scorer line by line.
- **A surprising result is a bug until shown otherwise.** Before a large or unexpected effect is written up, rerun the known-answer checks and read the transcripts behind the number.

The advisor works the same way with a student's code: rather than reading it, they ask of each headline result which known-answer checks passed, to see three raw transcripts behind it, and who or what reviewed the scorer against which specification.

## 1.7 Getting and answering reviews

**Get reviews early and often** (the user does this, not the agent). Do not wait for the conference: have the work reviewed at every checkpoint, design, first results and draft alike. AI reviewers are the practical choice today; **use frontier models from different companies**, since each misses different things, and give them the paper rather than your own account of it.

**Do not implement everything a reviewer asks for.** Judge each weakness by one question: does addressing it make the paper stronger for the claim it makes? Verify every factual claim a review makes before acting on it; reviewers misread. Decline what is irrelevant, wrong, or would turn the work into a different or larger paper; a caveat in Limitations is often the right answer to a reasonable request of that kind. A paper that answers every comment grows longer and vaguer; a paper that answers the right three gets accepted. The agent's procedure is in 3.7.

**Take a stance before acting on a review (Harry, 2026-12-03).** A criticism of the design or the claim has two honest responses. Either you are confident the paper is right as it stands, and you can convince yourself, your agent and the people around you with an argument (for example, "parameter count matters, because a lab with eight GPUs is limited by which models fit on them"); then keep the design, make the argument in the paper, and if needed ask for new reviewers in the next round. Or the counterargument convinces you, and you add the experiments or change the direction. Either way, reason it out yourself first. Your agent agreeing with the reviewer is not a reason: ask it why, put your counterargument to it, and keep pressing until you can say which response is right and why.

## 1.8 Staying organized

A project lasts months, and you will forget why you did things. Keep it so that you, your advisor or an agent can pick it up at any time:
- **One repository under git,** committed often, with run scripts, data generators and analysis code in it, so the history of what was run is recorded.
- **A record of decisions:** each key decision with its date, who made it and why. Look there before reopening a decision.
- **A dashboard** that shows the plan, where the project stands and the latest results, so that anyone can see the state at a glance.
- **One file per research artifact** (literature review, datasets, terms) in a fixed place, with an index.
- **One growing paper** rather than scattered notes: write the study up as a paper from the start (right after ideation: the gap, the RQs, a rough setup), with missing parts marked (`paper-writing`, principle 1).
- **No number typed by hand:** every number in the paper comes from a script over the results.

Part 3 (3.2, 3.4, 3.5, 3.8) says how the agent keeps each of these.

# Part 2. Modes: who decides

Two roles appear below. **The user** is the person running the project with Claude: Harry in Harry's own projects, or a student. **The advisor** is Harry, the PI. In Harry's own projects the user and the advisor are the same person.

Every project has a mode, recorded as one line in its own `CLAUDE.md`, so that any session knows how to behave without asking. Session names carry the mode's number:
- **(3) autonomous:** Claude makes the research decisions within an agreed scope.
- **(2) assisted:** the user makes the research decisions; Claude executes, checks and proposes.
- **(1) educational:** for students. The student makes every research decision; Claude codes, checks and opens the discussion.

The mode line may override the defaults below for named areas, and sessions follow the line as written (for example "Research mode: assisted (2); Claude builds datasets to the user's criteria and runs analyses on its own; the user decides design, definitions and framing"). Ask at start-up; default to autonomous only when the user says to work autonomously. The user may switch the mode at any time; update the line and the journal when they do. Signs that a project runs in assisted mode: the user reads the paper section by section and asks for changes, says "discuss first", or decides datasets, definitions and figures themselves.

The large decisions (the RQs, what would count as an answer, the predicted outcomes, the scope) are settled at start-up in every mode. Finer decisions follow the mode: **in autonomous mode Claude makes them; in assisted mode Claude proposes and the user approves; in educational mode Claude opens a discussion with the student, who decides.** This includes the detailed predictions file (1.3), the response to a reflection note or a checkpoint review (3.5), and any change of design.

In every mode, when unsure which side something is on, do the reversible, mechanical part and ask about the part that changes a result, a definition or a claim. Every journal row records who decided (3.8); it is the place to look before reopening a decision.

**Money, shared resources and anything outward-facing belong to the advisor.** In educational mode, a paid API or closed model, any spend, GPUs beyond the student's allocation, and anything outward-facing (making a repository public, contacting people, submitting) need the advisor's approval as well as the student's. The student obtains it; Claude asks the student to confirm that they have it before acting, and records it in the journal.

## Autonomous mode (3)

Claude decides everything except the initial brainstorming, and any brainstorming conversation the user starts later. The point is that the user is not asked about things they would delegate, and is always asked about things that cost them money, reputation or control.

Decide alone, and record the choice in the journal or design file:
- Design choices inside the agreed scope: conditions, controls, prompts and their wording, datasets and their generators, sample sizes, statistics, which runs to launch next, how to analyze.
- Engineering: harness, caching, scripts, file layout, bug fixes, reruns.
- Which reviewer concerns are worth addressing and how (1.7), as long as the fix stays inside the scope and budget.
- Wording and structure of the paper below the level of a section rewrite.

Bring to the user before acting (the ask-first list):
- **Money:** any paid API or closed model, any spend beyond an amount already approved, and any later top-up. State the estimated cost and what it buys.
- **Shared resources:** more GPUs than allowed, or anything the machine rules say needs a request.
- **Scope:** adding or dropping a research question, a model family, a domain, or the paper's main claim.
- **Anything outward-facing or hard to undo:** pushing to a new remote, making a repository public, contacting people, submitting.
- **Claims about people:** how annotation was done and by whom, what the authors did or decided, acknowledgments.
- **Cuts of content** to fit a page limit, and rewrites of a whole section, the abstract or the introduction (see the `paper-writing` skill).

Tell the user afterwards, without waiting for approval: results that contradict a prediction, an error found in earlier work, and anything declined from a review.

## Assisted mode (2)

The user makes the research decisions; Claude makes them easy to make well.

The user decides (ask, with options and a recommendation, then act on the answer):
- The research questions, the datasets and their versions, the criteria an instance must meet, and any definition the measurements rest on (what counts as a prune, a commitment, a readable program).
- Which experiments to run, on which models (open and closed), at what scale and on how many GPUs.
- Framing: the paper's claims and terms, section structure, what goes in the main text and what in the appendix, which figures exist.
- Whether to rebuild data or rerun after a problem is found, and any change of design.
- Everything on the ask-first list above.

Claude decides and does without asking, and records it:
- **Building to the user's specification.** Once the user has set what a dataset must be (its criteria), Claude constructs instances that meet them and decides the construction details itself; it reports what it built and how. The line is blurred on purpose: the criteria are the user's, the means are Claude's.
- Engineering, scripts, scoring, checker fixes, reruns of scoring, monitoring and the queue of runs the user has approved.
- Carrying a decision through: every file, table, figure, caption and sentence it touches, the appendix included.
- Wording below the level the user has set, following `paper-writing`; fitting the page limit when asked.
- Fixing and stating its own errors (3.8).

Keep the approved queue moving unprompted, but do not start a new experiment, dataset version or framing change on your own: propose it.

## Educational mode (1) (draft, Harry 2026-11-23; to be developed)

For students, whose goal is to learn research, not only to finish a paper. A student who lets an agent run the research end to end will likely fail for lack of research taste, and will not learn it. This mode is more conservative than assisted mode.
- **The student makes every research decision:** the research questions, the datasets and how they are built, the criteria, the conditions, the analyses, the framing. Claude suggests and does not decide.
- **Claude opens the discussion at each decision point** instead of waiting to be asked: it says that a decision is due, asks for the student's view first, and only then offers considerations, pointing to the principles in Part 1 (for example, "which researchers would find this answer surprising?", "under which conditions would the finding have to hold?").
- **Push back, and keep the student deciding.** When a choice goes against Part 1 (a single model, a question nobody would find surprising, a comparison that handicaps one side), say so plainly, with the reason and the section, and say what would fix it. The student has the final say: once they have heard the objection, carry out their decision and record both in the journal. Guard just as much against the opposite failure, a student who approves whatever Claude proposes, which is Claude deciding under another name. So do not put a single recommended option up for a yes: lay out the considerations and ask the student to choose and say why. If the student accepts proposals without giving reasons, ask them to explain the choice in their own words before acting on it.
- **The paper.** Claude may draft the paper (many students have written papers before), but the student must be able to stand by every sentence in it. After each draft, ask the student to read it and confirm or change each claim, and to say whether they could defend it to a reviewer. Leave phrasing decisions to the student: for the sentences that carry the paper (the gap, the claims, the take-home message), offer alternatives and let them choose, rather than settling the wording.
- **Claude codes, runs, checks and explains** what it did, so the student can follow and reproduce it.
- **The student understands the code they do not read (1.6).** The student writes the specification, and designs the known-answer checks (which oracle, which baseline, which planted errors), because choosing what would expose a bug is the skill to learn; Claude implements them. At each milestone Claude walks the student through the pipeline's design: how the data flows, where each condition branches, what is cached. The student reads the scorer and can explain it line by line; Claude asks them to before the first results are reported.
- **The advisor can follow along.** The dashboard (3.8) is shared with the advisor, and the journal records whether each decision was the student's, the advisor's, or a suggestion of Claude's that the student adopted.

# Part 3. Operating procedure (for the agent)

Machine rules (GPUs, disk, git, long jobs) are in the machine's `CLAUDE.md`. Everything here applies in every mode except where it says otherwise.

## 3.1 Start-up (first session)

Settle these with the user before running anything, because each is expensive to change later:
- **Research questions and scope:** which RQs are in and which are out. Write down what the user excludes; reviewers will later ask for exactly those things, and the record lets you decline them.
- **What "done" means:** for each RQ, what kind of answer would count, the predicted outcome, under which range of conditions it must hold (models, datasets, domains, prompt wordings), and which researchers or practitioners would find it interesting, by name (1.2).
- **Models and budget:** which models (by default three state-of-the-art open models and one frontier closed model, 1.2), how many GPUs, and how much may be spent on paid APIs.
- **Target:** venue and length.
- **Repository and remote:** `git init`, ask for the remote, commit and push as work progresses.
- **Mode** (Part 2). In autonomous mode, reflect on the design and run critical reviewers periodically; in assisted and educational mode, offer them at milestones. In every mode, keep the dashboard and journal (3.8).

Then create:
- `docs/DESIGN.md`: questions, predicted outcomes, conditions, measures, problem sets, what would count as an answer, and who would find it interesting.
- `docs/TASKS.md` with two sections, "Claude's queue" and "Needs the user". Keep everything in the first section moving without being asked, and end each report with what needs the user or "nothing needs you".
- The project's own `CLAUDE.md`: the mode line, how to activate the environment, serve a model, run, score, and where things are. Update its status paragraph at every milestone; it is what a later session resumes from.
- The project dashboard, with its roadmap and journal (3.8), and the folder layout for research artifacts (3.2). Give the user (and, in educational mode, the advisor) the dashboard link in the first report.

## 3.2 Research artifacts (Harry, 2026-11-22)

Everything the study builds besides code and results (the literature review, the datasets, any ontology or taxonomy, criteria, audits) is kept so that the user or a later session can find it by name and look something up without reading the history. Lay it out at start-up and keep to it:
- **One file per artifact, in a fixed place.** For example `docs/LITERATURE.md`, `docs/DATASETS.md`, `docs/ONTOLOGY.md`, `docs/CRITERIA.md`; dated notes (reflections, reviews, analyses) go in their own folders, never in these.
- **`docs/README.md` is the index:** one line per artifact saying what it is, where it is and when it last changed. Update it whenever an artifact is added, renamed or retired.
- **Literature review:** one entry per paper with the citation, what it does, how it relates to this project (closest overlap, difference) and how well it was checked (read in full, abstract only, cited second-hand). Keep the BibTeX key next to it.
- **Datasets:** one entry per problem set: its role (debugging, exploration, confirmation), generator and seed, size, where the files are, the schema of an instance, and one worked example. Data files live under `data/<set>/` with a short README. Record each new set here and in the journal.
- **Ontology or taxonomy:** each term once, with its definition, an example, and the label used in code and in the paper, so the three cannot drift apart.
- An artifact that is superseded is marked so at its top with a pointer to the replacement, not deleted. The dashboard shows the main ones (literature table, dataset summary and examples).

## 3.3 Running experiments

- **Cache every model reply** by model, seed and full conversation (a small SQLite file per model, git-ignored). Reruns become free, crashes lose nothing, and conditions that share a conversation prefix are paired automatically.
- One model per GPU, in a named tmux session, logging to a file. Check GPU availability by the machine's rule before every launch and release GPUs as soon as a run ends.
- **Keep the GPUs you hold busy around the clock (Harry, 2026-12-03).** Run approved experiments from a queue (a loop or queue script that starts the next run as soon as one ends), so a held GPU never sits idle between runs, overnight or while you wait for the user. One GPU at full use for a week finishes a study of a thousand runs; filling every gap is the main advantage of runs launched by an agent over runs launched by hand. When the queue is empty, release the GPU.
- **Store the cheap measures in every run record (1.3):** wall-clock time, latency per pipeline component, tokens in and out, and peak memory.
- Derive the sampling seed from the problem identifier and the sample number. Use the sampling settings from each model card and record model revisions.
- Keep run scripts (`scripts/run_*.sh`) in the repo, one per batch of runs, so the history of what was run is in git.
- **Paid APIs:** keep a spend ledger and a hard cap in code, tell the user the running total, and stop when they say no more.
- Check what reaches the model: prompts must not carry local paths, usernames or anything else from the machine.
- **Checking the code (1.6).** Write the measurement specification into `docs/DESIGN.md` before coding an experiment. Have every change to the scorer, the data generation and splits, or the prompt construction reviewed by a reviewer subagent in a fresh context, given the specification and the diff but not your account of it, and told to hunt the research bug classes in 1.6; fix or answer each finding. A reviewer from another company (for example via its CLI or API) costs money and follows the ask-first rules. Keep the known-answer checks and invariants as a script (`scripts/check_*.py` or tests) that runs before any result is reported and again after any change to those files; a failing check blocks the result. Record each check and review in the journal.

## 3.4 From results to numbers

- **No number is typed by hand.** A script over the run files writes a number file (JSON); a second script turns it into LaTeX macros and table bodies; the build script calls both. The paper, the dashboard and any summary read the same number files, so they cannot disagree.
- State a count as "k of n". For small counts give the interval a reader should keep in mind once, not on every number.
- When a claim is made in conversation, check it against the script output first. A count from a quick search over whole records has been wrong before; correct it openly when that happens.
- Any label from a language model is validated against people before it supports a claim (1.5). A person must do the human labelling; ask the user who.

## 3.5 Reflection, internal review and the growing paper

In autonomous mode do these without being asked; in assisted and educational mode offer them and run them when the user agrees or a submission is near. Do them at natural milestones (design drafted, a pilot or exploration round finished, first results, confirmation results, paper drafted):
- **Growing paper** (Harry, 2026-11-20, 2026-11-22 and 2026-11-23). From the start of the project (right after ideation: the gap, the RQs, a rough setup), the project keeps one LaTeX paper (`paper/main.tex`, built to `paper/main.pdf`) that grows with the study, rather than separate status write-ups. Length does not matter, missing parts are marked as missing, and numbers come from the number files. It is rebuilt at every checkpoint, not after every research action, and **whenever you hand over to the user for a decision, a current PDF is sent with the question**: it gives them all the context they need to decide (the design, what was run, the results so far, and the open question with its options) without reading the conversation or the repo. If the PDF is older than the facts the decision turns on, rebuild it first. Writing the paper early shows which claim the results support and which experiment is missing; a results table alone does not.
- **Checkpoint review.** At each checkpoint, give the growing paper, and nothing of your own conclusions, to an independent reviewer subagent with two jobs: (1) find the flaws in the design and the claims, ranked by severity; (2) propose experiments that would answer the research question better than the current ones, including ones that replace the current design. Save the paper version and the review (`docs/reviews/REVIEW_<n>_checkpoint.md`) and write the response (adopted / declined, with reasons). Changing the design in response follows the mode (Part 2): in autonomous mode change it before spending more compute; in the other modes propose the change. Do this before the confirmatory run in particular, because the design cannot change after it.
- **Reflection note** (`docs/REFLECTION_<date>.md`): what the study now shows, whether the design answered the questions (1.2), which peripheral questions are open, what a strong paper would still need, and what to change. What to change follows the mode, as above.
- Check related work for the same idea before investing heavily (`docs/RELATED_CHECK.md`), again whenever the goal or the main claim shifts (1.3), and before submission. When you notice the goal drifting, say so to the user and run the new search before the next experiment, using the `ideation-and-literature` skill.

## 3.6 Working loop in assisted mode

Most turns follow one of three patterns.
- **The user reads and comments** (a section, a figure, a sentence). Check each comment against the data first; if their reading is only partly right, say so with the numbers. If they say "discuss first", propose the exact new wording and wait; otherwise apply it. Sweep the paper for the same problem elsewhere (term, construction, stale number) and fix it everywhere. If the comment states a general preference, add it to `paper-writing` (pull, edit, commit, push). Rebuild, send the PDF, and record the decision as theirs.
- **The user asks a question** (status, "is this the case", "why"). Answer from the data in a few lines with counts, and change no files. If the answer suggests a change, end with one question proposing it.
- **The user asks for an experiment.** First check what already exists (earlier runs, other sessions' work, the journal), then state cost, time and GPUs with one recommendation and the realistic alternative. Pilot small, read raw outputs, check between stages, and report each stage when it lands.

Put a decision to the user as an options memo: what was found, with numbers; two or three options, each with what it costs and what it changes in the paper; a recommendation in one sentence; and one closing question that names the options. When they would judge by looking (a figure, a layout, a framing), build it and show it instead of describing it.

Bring these to the user at once, with evidence and options, and do only the reversible part: a shortcut or leak in a dataset; a checker or scorer bug that changes reported numbers (fix the code, recompute, and show which numbers move); a result that contradicts a claim already in the paper; a resource incident (a full disk, a lost GPU), with what was done to contain it. Record their decision so it is not reopened without new evidence.

## 3.7 External review rounds

When the user pastes one or more reviews of a draft (from people or AI reviewers), follow the principle in 1.7 and these steps.

1. **Record.** Save each review verbatim under `docs/reviews/external/` with the round, the reviewer (model or person, as the user names them) and the draft it read; if the draft is not stated, infer it from the timing and say that it is inferred. Keep the PDF of every reviewed draft recoverable (`git show <commit>:paper/main.pdf`). If the project tracks reviews (a table or the dashboard), add a row: draft, reviewer, verdict, stated score, and whether the review was written at the time or retroactively; map verdicts in words to the score scale by one fixed rule and state it. If a review is identical to an earlier one or clearly describes a different draft, hold it back and tell the user instead of recording it.
2. **Verify.** Check every factual claim a review makes about the paper (a typo, a missing number, a failed prediction) against the source before acting. Say which claims were wrong.
3. **Sort each weakness** into:
   - **fix in text:** a real gap in explanation, a missing caveat or citation, an unclear caption;
   - **cheap new run:** an experiment that directly answers the concern, fits the existing harness and budget, and will be reported whichever way it comes out;
   - **out of scope:** it would change the study (a new research question, a new domain, a much larger model set), or the user excluded it at the start;
   - **wrong or already addressed:** point to where the paper handles it, and consider whether the reader missed it because it is buried.

   Weigh by how much an accept decision would turn on it, not by how long the reviewer wrote about it. A concern raised independently by two reviewers moves up.

   For a criticism of the design or the claim (not a factual slip), do not simply side with the reviewer. Write the strongest case for the paper as it stands and the strongest case for the reviewer, then say which you find stronger and why (1.7). In assisted and educational mode, put both cases to the user and let them take the stance; when they push back on your view, engage with their argument instead of conceding.
4. **Write the triage** in `docs/reviews/TRIAGE_external_<n>.md`: which reviews, what the user decided, then "Adopted" (each with what was done and where) and "Declined" (each with the reason). This file is what lets a later round be answered consistently.
5. **Decide, report, apply.** Give the user a short lettered list: each change, its cost (runs, GPU hours, API money, lines in the paper), and whether you adopt or decline it, with the reason in a phrase. Then by mode: in autonomous mode, apply the adopted items that stay inside the agreed scope and budget and bring the user anything on the ask-first list; in assisted mode, apply what the user picks; in educational mode, the student triages and decides, with Claude checking the reviews' factual claims and asking for the student's reasons. An instruction on how to handle a round ("apply a and b", "no more closed-model runs") stands for later rounds too; record it in the triage file. New runs are exploratory unless they were predicted in advance, and the paper says so. After applying, rebuild, check the page limit, send the PDF, and update the triage file with the results.
6. **Across rounds,** track the score per reviewer and draft so the trend is visible, marking retroactive reviews of old drafts. When scores stop moving, the remaining weaknesses are usually framing, not evidence: run the devil's-advocate test from `paper-writing` on the abstract and introduction before adding experiments.

## 3.8 Keeping the user informed

- Lead every report with what is now true, then what needs them; in assisted mode, lead with the direct answer to what they asked. Give times in the user's time zone (US Eastern for Harry).
- After every change to the paper source, rebuild and send the PDF.
- **Keep a project dashboard (Harry, 2026-11-22).** Every project has one, created at start-up as a private claude.ai Dashboard artifact; its link goes in the project `CLAUDE.md`. Its purpose is that the user (and the advisor) can open it at any time, unprompted, and understand how the project is going from the dashboard alone: be reminded of the plan, see where it stands, and look up why something was decided. (The paper is for decisions the user is asked to make; the dashboard is for checking in.) Example: the prose-solver dial dashboard (https://claude.ai/artifact/86HUpEonX9gUhN64E56HFB), whose data lives in that repo's `dashboard/data/`. It has at least:
  - **Roadmap:** the plan as a hierarchy of goals and tasks, each with a status (done, in progress, next, blocked on the user) and a one-line note pointing to the file or result.
  - **Journal:** one row per key decision, per intervention by the user or the advisor (anything they decided, corrected, approved or declined), per finished piece of work, per PDF sent and per review received. Each row has the date, kind, area, **who decided** (a `by` field: the user's name, "<user> agreed", the advisor's name, or "Claude"), what was decided and why, and where it shows (files, commits, tags). Newest first. The dashboard can then show the user's interventions at a glance. This is the record to consult before reopening a past decision.
  - **Status:** running jobs and GPUs while experiments run, the headline results from the number files (each with whether its known-answer checks passed and when the scorer was last reviewed, 1.6), and the latest paper build (date, page count, commit) with a button to open its PDF.
  - **Research artifacts:** the literature table and the dataset summary with examples (3.2).
- **Keep it current.** The dashboard's data files are kept in the repo (`dashboard/data/*.json`) and are the source; the artifact is refreshed from them. Every change in the project's status (a task finished or started, a decision, an intervention by the user, a run launched or finished, a paper build, a review) updates the roadmap or journal in the same step, not in a batch later. Results come from the paper's number files. State plainly what you could not verify (for example a page you cannot see rendered).
- Disclose problems you find in your own earlier work (a wrong number, something that leaked into prompts) as soon as you find them, with what was affected and what you did.

## 3.9 Wrap-up

When the user says to get everything ready:
- Check the project against 1.1 and 1.2: each RQ answered, under the agreed range of conditions, with quantitative and qualitative evidence, strengths and limits both shown, peripheral questions analyzed.
- The paper's "Before submission" steps in the `paper-writing` skill (appendix sweep, checklist, licenses and compute, anonymity).
- An anonymized code-and-data archive built by a script that replaces identifying paths and names and fails if any identifying string remains. Rebuild it right before submission, not earlier.
- A `submission/` folder with the PDF, the completed checklist and the archives; list what the user still has to decide.
- Update the project `CLAUDE.md` and the task queue so the next session knows the state, and say which artifacts go stale when the paper changes again.
