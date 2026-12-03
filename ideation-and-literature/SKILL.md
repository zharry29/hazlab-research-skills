---
name: ideation-and-literature
description: How to find and vet research ideas and review the literature for Haz Lab, from brainstorming candidates through rounds of literature search, adversarial critique and positioning to a project-ready pitch and handoff. Use when Harry or a student asks to brainstorm a project, generate, vet or kill research ideas, check whether an idea is novel, do a literature review or related-work search, position a paper against prior work, or turn an idea into research questions and a plan. Use it together with the research skill, which covers running the project once the idea is chosen.
---

# Research ideation and literature review

First draft (Harry, 2026-11-23), distilled from ideation sessions; to be developed.

Roles are as in the `research` skill: **the user** is whoever is working with Claude (Harry or a student), and **the advisor** is Harry. In educational mode the student proposes and judges the ideas, and Claude asks questions, searches and critiques; it does not hand the student a finished idea.

What makes an idea worth pursuing is set out in the `research` skill: a publishable paper is an empirical proof of the limit of a method (1.1), novelty lies in what the work establishes rather than in how new the topic sounds (1.1), and a project is done when its research questions are answered under thorough conditions (1.2).

Haz Lab studies LLMs as formalizers (natural language → PDDL, MiniZinc, Z3, Lean, Python, then a solver). Ideas should connect to that agenda unless the user says otherwise.

## 1. Ground yourself first

- Read the lab's agenda and recent papers (Haz Lab project docs, dashboards, website) before proposing anything. Know which lab results already exist, so that you neither repeat them nor contradict them.
- If unclear, ask what the idea must satisfy: impact, novelty, feasibility; whether it must be doable mostly by an agent with little labeling; the compute available (for example Anvil or ACCESS credits); whether training is in scope.

## 2. Generate broadly, and expect most ideas to die

- Propose many candidates, not three polished ones. Good ideas rarely meet impact, novelty and feasibility at once, so plan for many rounds.
- For each candidate, state in one line each: the question, the hypothesis, why it matters, and the cheapest experiment that would show it.
- **Check the premise against evidence before investing.** The user has to be convinced that the problem exists. For example, "models lack faithfulness" is not established if the lab sees no such failure on IPC domains like Blocksworld. Say where the effect should appear and why; if the lab's own results argue against it, say so.
- When asked, give a concrete illustrative example of the hypothesis, clearly labelled as constructed, not observed.
- **Watch for designs that are true by construction:** the result is guaranteed by the setup (for example, hiding information from the formalizer and then showing that it omits it). Redesign so that the question is real.

## 3. Literature review in incremental rounds

- Each round widens or sharpens the search: synonyms and neighboring fields (math autoformalization, constraint programming, operations research, theorem proving, safety, RL with verifiable rewards), not only the idea's own vocabulary.
- Fan out with subagents for broad searches. Check arXiv for the last few months explicitly: the area moves fast, and the closest threat is often weeks old.
- **Argue both sides:** build the strongest case that the idea is not novel, then the case that it is. Argue importance separately from novelty.
- **Kill or demote ideas honestly.** Typical reasons: a crowded area (many papers on the same angle); a paper already does it (for example, solver-reward RL for PDDL); the gap is a thin niche, new along only one narrow axis that reviewers will dismiss; the only new thing is the method (being the first to train with method X on benchmark Y) while the problem is already solved, with about 95% reported on its data; or the problem is half solved, so the paper would be held to finishing it fully or elegantly (`research` 1.1, "Find a nail, not a hammer"). Prefer a problem nobody has solved, where any method that works counts.
- **Search again whenever the goal drifts** (for example from rollout efficiency to accuracy): the new goal has its own, often crowded, related work, and a review done for the old goal, or a month ago, does not cover it (`research` 1.3).
- A thin niche can sometimes be rescued by generalizing (for example, single-language RL → transfer across languages and problem families) or by framing the work around a unifying framework. Re-check novelty after any reframe.
- Mark every paper read only from its abstract or in part, and list those as "read in full before relying on". Flag numbers you could not verify. Keep the review in the project's `docs/LITERATURE.md` in the format of the `research` skill (3.2).

## 4. Adversarial critique of the survivors

- After an idea survives, have a separate subagent critique it as a skeptical reviewer: novelty threats, confounds, missing controls, feasibility, "so what". Decide whether the idea is still defensible, and say why.
- Fold the critique back in: controls that separate explanations (for example same-budget baselines, oracle conditions), failure decompositions, and the narrowest defensible novelty claim.

## 5. Positioning

- Keep the novelty claim narrow. Say what is already established and claim only the gap ("the first controlled measurement of X compared with Y"), not a broad statement that reviewers can cite against the paper.
- Write a works table: each work, what it does, and what it leaves open for this project. Include the lab's own earlier papers and say how the new work differs from them.
- When the claim is a combination of features, add a feature-comparison table (rows: works; columns: the project's distinguishing features).
- Anticipate objections and give a one-line answer to each.

## 6. Turning an idea into a project

- Write the research questions, each paired with how it will be answered (data, conditions, metric, control) and what result would count (`research` skill, 1.2). Fix definitions of success before running (for example, what "transfer" means).
- Repeating known comparisons on new (smaller, open) models is fine as a baseline stage; say so.
- **Data:** prefer procedural generation from structured parameters (it avoids contamination and scales for training); check licenses and do not redistribute unlicensed sets; make problem text natural (`research` skill, 1.4).
- Don't force symmetry (for example, every problem in every formal language); use the natural fits.
- With limited compute, plan in stages with decision gates so that nothing needs rerunning: freeze versions, pilot before scaling, save all outputs and checkpoints.

## 7. Deliverables

Match what the user asks for. Typical outputs:
- **A pitch:** a one-sentence gap and novelty statement, the research questions, the data and a title, as a Claude Doc.
- **A research-agent handoff** (Markdown): question, illustrative example, design, controls, metrics, novelty claim, related-work table, risks, open checks, first milestone.
- **A coding-agent handoff:** one document merging the plan, the decision gates and an engineering spec, with explicit deliverables and rules for what to ask the user before doing.

Save durable outputs to the Haz Lab project. Keep a record of killed and demoted ideas, each with its reason, so that they are not proposed again.
