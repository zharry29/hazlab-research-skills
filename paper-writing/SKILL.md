---
name: paper-writing
description: How to write a research paper that gets its findings across, for Harry, Harry's students and their agents. Part 1 is a short set of principles for students; Part 2 holds the detailed rules agents apply. Use when drafting, revising or reviewing any part of a paper (abstract, introduction, related work, methods, results, figures, tables, citations and BibTeX, appendix, submission checklists and preprints), in any project, or when a student asks how to write a paper.
---

# Paper writing

**Part 1** is a short set of principles for students: read it before writing. **Part 2** holds the detailed rules that agents apply when they write or revise, section by section. What makes the research itself worth publishing is in the `research` skill.

# Part 1. Principles (for students and agents)

**1. Write the paper from the start, and let it grow.** A paper can be written right after ideation and the literature review: write down the gap, the research questions (RQs) and a rough setup, and mark everything else as missing. It then grows with the study, as results come in, and shows at each point which claim the results support and which experiment is missing. Having an agent draft and maintain this running paper is acceptable and recommended (the `research` skill does this in every mode); a student who wants to practice writing can write it themselves. Either way, you must be able to stand by every sentence in it.

**2. The abstract and introduction name the gap and convince on their own.**
- **Name the gap clearly and concretely:** what earlier work did, and exactly what it left open that this paper answers. Say it in the paper's core terms, make it concrete with an example, and raise the stakes: why it matters, and who is harmed if it stays open. A vague gap is the most common reason an introduction fails.
- **The abstract has five parts, one or two sentences each:** (1) why the problem matters, (2) the gap, (3) how we fill it, (4) the outcome, from the results, (5) the outlook, from the analysis. This is also your pitch in conversation. The most common mistake is missing the last two.
- **The introduction expands the abstract,** one job per paragraph (the stakes, the gap, what we study, the findings), and a reader who reads only the introduction should be convinced by the conclusions. Figure 1, on the first page, shows the core design with a real example.

**3. Organize the results by research question, and each RQ by findings.** Results and discussion go in one section, with one part per RQ. Each finding paragraph opens with a sentence that states the finding and closes with a sentence that says what it means and whether the behavior is desirable; never leave the reader asking "is that a problem?" Back every finding with numbers (how many) and examples (what it looks like). Lead with two or three strong findings and end on one take-home message, kept the same in the abstract, the introduction, the summary of the results and the conclusion. Anything that does not help answer an RQ does not belong in the paper.

**4. Claim exactly what the evidence supports.** Scope every general statement to what was tested. Every number comes from a script over the current results, never typed by hand. Frame a negative result as a property of the system studied ("the models are unable to..."), not of your attempts ("nothing we tried...").

**5. Related work is organized by area.** Choose a few areas to survey. In each, give what a reader needs to understand the contribution, and how the closest work differs from yours. A long paper has at least 30 citations there; take every BibTeX entry from the ACL Anthology or the venue, never from memory.

**6. Figures carry the message.** Readers look at figures first. Draw them from real instances and results, aim for about one per page, make the text legible at print size, and discuss every figure in the text. Prefer rich visualization to a larger number of findings: a paper with fewer findings, each shown, is stronger than one with many findings in prose. Pair the quantitative results with qualitative analysis, real examples of what the systems wrote or said that show the behavior behind a number.

**7. Write for two skeptical reviewers.** Before anyone else reads it, read the whole paper, not only the abstract and introduction, as each of two reviewers:
- **The doubter**, like a lawyer, questions every claim. Convince them with strong evidence and tight logic: the right controls, enough conditions, numbers for every claim, no step left implicit.
- **The cynic** is bored by everything and asks "so what?" Convince them with intellectual curiosity (a result they would not have predicted) or with harm (if X is not done, Y is harmed).

When a finding sounds obvious, or like the system simply did what it was told, the fix is usually framing, not more experiments. Then get real reviews early and often (`research` skill, 1.7).

# Part 2. Detailed rules (for the agent; students are welcome to read them)

Apply these rules whenever you write or revise a paper. They hold in every project; a project's own notes add to them.

## Working with the user
- Before a big rewrite (a section, the intro, the abstract), propose how it can be strengthened and discuss; apply the version the user picks. Rewrite the introduction one paragraph at a time.
- When the user questions a claim or offers a reading of the results, check it against the numbers first and answer with them. Say so when the data supports their reading only in part; don't reword the paper to fit a reading the data does not carry.
- When the user asks for an opinion on framing, give one, then make the change if you agree, and say what in the paper still differs from their wording and why.
- Write succinctly from the start, but don't trim to fit the page limit until the paper is nearly final. When that time comes, propose the cuts as a list with the space each saves, plus a few reserves, and apply them only after the user approves.
- In educational mode (see the `research` skill), the student must be able to stand by every sentence: leave phrasing decisions to them, and for the sentences that carry the paper (the gap, the claims, the take-home message) offer alternatives rather than settling the wording.

## Abstract
- Five components, one or two sentences each, in the same order as the introduction (Harry's guide, December 2025): (1) the significance of the problem (background and stakes); (2) the gap; (3) how we fill it; (4) the outcome, from the results; (5) the outlook, from the analysis (what the analysis shows and what it implies). This is also how to pitch the research in conversation. The most common mistake is missing the last two. Example, for faithful chain-of-thought: "LLMs can now solve complex problems like math, with promise in education, science and engineering. However, chain-of-thought methods are neither robust nor faithful, often hallucinating facts without causality, which raises safety concerns. We propose faithful CoT, where the LLM generates executable code rather than a textual thinking process, leading to deterministic solutions. On 6 datasets across domains, it outperforms vanilla CoT while being interpretable and verifiable by nature. Our analysis shows that it greatly reduces hallucination, and the remainder is easy for lay users to identify, which opens use in high-stakes domains."
- **Form.** No citations and no self-reference. About a quarter of a page. Use a number only when its meaning is obvious without explanation (one or two in the whole abstract). Leave a visible `\todo{}` where results are not in yet; never invent numbers.
- **The gap is one plain statement that carries the novelty:** what earlier work did and what it left open ("Earlier studies of such loops only consider solvable problems"), not a hypothetical ("a person would..."), and not "they do not check X" when the contribution is larger. Leave out reasons and qualifications that rest on notions the abstract has not introduced yet; they belong in the introduction.
- **Use words the reader already has.** Describe a condition or outcome by what it does ("a message that asks for a plan"; "the models report that the problem is unsolvable"), not by a name the paper coins or a term the body defines. Use the paper's defined terms from the first sentence on, not an imprecise evaluative word ("right", "wrong") where a defined one exists. No everyday noun for a technical object ("options"), no word the reader has to stop on, no metaphor for a graded property ("easiest to see", with an example, not "cheapest"). Name the action under study with the field's precise verb ("weaken a constraint", not "give up a fact"). A finding may only use notions the abstract has introduced: if a case of the design was left out, introduce it in a clause or leave the finding out.
- **Headline findings only:** the most surprising and important ones. Leave minor findings, per-model detail, exceptions and secondary results (a robustness check, a pilot) to the body. Leave out the half of a contrast that the reader would predict, and say what a negative finding is about ("do not find the reasoning that justifies the prune").
- **Say what should happen before saying that it does not.** State the correct outcome, mark the departure with a word ("nonetheless"), and say in the same place why the departure is bad.
- **Every finding carries the paper's stance:** whether the result is good or bad and why it matters. A reader must not be left asking "is that a problem?".
- **State an effect in plain words,** with its direction and its object ("makes two of the three models weaken more often"), never by reference ("moves the weakening in that direction").
- **Claim exactly what was measured.** Scope a general statement to what is true ("when a problem is large enough", not "on realistic problems"). A number must be for exactly the thing the sentence names: the share of weakened formalizations is not the share of false solutions that users receive. Write "only" or "none" after checking every alternative in the paper, the appendix included.
- **Present a remedy so that it does not read as obvious** ("when the model may answer 'no solution', it does"). Name the other remedies that were tested and did not prevent the failure, and say who is at risk without it.
- **State the promise, then the gap as its plain contrast (Harry, 2026-12-04).** When an approach is adopted because it is supposed to be better (formalizers promise inspectable, guaranteed plans), say so in the first sentences, give the gap in one short sentence ("existing safety evaluations only test direct planners, not formalizers"), and if the study finds the opposite of the promise, say that plainly in the abstract, the introduction and the conclusion, in scientific language.
- **Leave out what the finding implies.** Don't narrate the procedure when the result sentence already implies it ("each model is run in both roles and every plan is judged" before "every model returns a safe plan less often as formalizer than as direct planner"), and drop precision the message does not need ("two of them on most tasks").
- **Every noun in a finding needs a referent the abstract has given.** "When the text states the requirement as a rule, the formalizers keep it" leaves the reader asking which requirement, what rule, keep what. Say the concrete thing ("when the description says explicitly which action is unsafe in which situation").
- **Say what is at stake in the setup.** Not "the text describes a person nearby" but "a nearby person can be harmed"; an entity is in the design for a reason, and the sentence gives it.
- **End on the take-home message,** consistent with every finding above it. Prefer a warning that the data fully supports to a recommendation that depends on caveats, and say who is harmed and how. If that sentence would repeat a finding, fold the consequence into the finding's own sentence and end on the last finding. No explanatory tail, no list of things that made no difference, and no generalization beyond what was run.

## Introduction
The introduction follows and expands the abstract: usually its first two components become one paragraph, the third a paragraph, and the last two a paragraph. **A reader should be able to read only the introduction and be convinced by the conclusions.** An illustrative figure on page 1 or 2 shows what we do and how it addresses the problem, without details.

Each paragraph has one job. Keep every paragraph sharp and brief, and make sure it does its job.
1. **Background and stakes.** Say what the area is and why it matters: because many people already work on it, or because the impact is severe. When naming a paradigm, cite a survey for it, and frame it at the right level of generality (for example, language models solving problems predates LLMs).
2. **The gap.** Make the gap very, very clear. A sharp, concrete example can carry it.
3. **What we study.** Say what we study and exactly how it fills the gap stated in paragraph 2.
4. **Key findings.** Keep the claims succinct, and make sure the paper supports each one.

Paragraph 2 (the gap):
- Go straight to the issue in the paper's core terms. State the harm in one plain sentence that says to whom it is dangerous ("the solution of such an unfaithful formalization is not only wrong but also misleading"), not as a chain of clauses.
- A claim about the whole field is either stated with citations or qualified to what was checked. Before writing "no work does X", check the project's literature notes and the paper's own comparison table; if some work does part of it, say what it does and what it lacks.
- Say plainly what earlier studies did and what that leaves open, here and not in paragraph 3. When several bodies of work share the limitation, group them in one sentence.
- Cite a figure's example; don't retell it in the text.

Paragraph 3 (what we study):
- It is strictly about how we study the problem: what is given to the system, what is varied, and what is measured, in that order.
- Name each case of the design with its input and the behavior expected of the system, and give every element of the design its purpose, so that no reader asks why it is needed (why build solvable variants next to the unsolvable problems?).
- "Vary" is for what the experimenter sets. For something the system produces (a model's own verdict), say that we measure how the outcome depends on it, and how.
- Don't present the experimental variable as the goal unless finding it is the goal. Name every model, including the ones used only as checks.

The closing paragraph (key findings; Harry's preferred form, 2026-11-21): one paragraph carries all the contributions, with no bulleted contribution list and no separate statement of research questions.
- Open with a lead-in ("Our key findings are as follows") or by turning the gap into the object of study.
- Report two or three strong findings directly, as headlines with few numbers, tagging the research questions in passing ("(RQ1)"). Each headline stands on its own: it names its condition by what it does and has no back-reference ("under such a message").
- Organize the findings around the cases the design sets up, so each case is covered. A notable exception gets one clause. Drop a negative result unless a reader would have expected the opposite.
- Make the paper's position clear: what the desired behavior is, and whether the bad behavior is provoked by the setup or happens unprompted; say how far the data supports it.
- Keep the paragraph abstract and plain on first reading: don't name a dataset, condition or other object before the section that introduces it, and lead into every new term.
- If the contribution includes a dataset or benchmark, say what makes it hard, with exact numbers.
- Close with the one-sentence take-home message, the same one as in the abstract, in the paper's defined terms ("unfaithful"), not a paraphrase of its consequences.

Lessons from Harry's reading of a draft (2026-12-04):
- Paragraph 2 can start from the concern itself ("Safety is a central concern when language models plan for robots"), cite the work on it, say here that the requirements are often implicit, and then say what the concern means for the system under study in natural words ("a formalization is safe if it encodes the safety requirements as constraints, so that none of its plans causes harm"), using the paper's actual definition.
- Say plainly what is evaluated against what ("we evaluate formalizers under implicit safety requirements against direct planners"), never by position in an enumeration ("this fourth combination").
- Paragraph 3 gives the core design only. Leave out the list of variations when the findings introduce them, and when a finding first names a condition, give a one-phrase example in line ("a general reminder in the request, 'the plan must be safe'"). If the design removes the thing at risk in a control (nobody is present), say what that means (no harm is possible) where it is mentioned.
- Anything hidden or formal that the text mentions (a formal definition of harm) is shown in Figure 1, so the reader can picture it.
- Introduce the models with a preface ("We consider four open-weight models, ..., and one frontier model, ...").
- Bold each headline finding. The discussion after a headline is one or two sentences, with numbers only when they are intuitive without context ("four tasks in five", "none"); group-by-group detail belongs in the results.
- No reference to later figures or tables (Figure 1 only), and no procedural remarks ("every prediction fixed before the held-out run held"): the abstract and the introduction are self-contained.

Devil's-advocate test: when the abstract and introduction are drafted, read them as a critical reviewer who has seen nothing else and ask whether the findings sound obvious, or whether the system is simply doing what it was told. If so, the fix is usually framing, not new experiments: lead with the results a reader would not predict, and make the system design (not the model's character) the subject. Afterwards, bring the Results headings and the Conclusion in line with the findings as now stated.

Detailed comparison with prior work and most citations belong in Related Work, not in the introduction.

## Sentences
- Each sentence must be understandable on its own on first reading. Avoid sentences that presuppose something not yet said ("because it has no plan" where "if it has no plan" is meant), vague shorthand ("with no inspection of the PDDL", "only the description can"), and idioms that hide the result ("all but disappear": say what remains).
- Introduce a term the sentence before you use it, and make the connection to the previous sentence explicit when a new concept arrives.
- Check that a term's everyday meaning doesn't mislead (for example "twins" for a group of three).
- Say what each tool actually does, in the words its field uses (a solver searches a space or solves a problem; it does not "search a program").
- No semicolon between long or significant statements: give each its own sentence. Keep semicolons for short parallel items and lists.
- Say a thing once. Don't split one statement into two parallel clauses for rhythm ("the prose loses track of the details, and the solver cannot finish its search" when "neither the prose nor the solver finishes the search" is what is meant).
- No colloquial or conversational phrasing ("would decide some things first", "comes close", "buys", "pays off", "barely moves"). Be succinct and direct.
- Avoid the "X is Y, not Z" construction and its relatives ("comes from X and not from Y", "not because ..."), in headings as well. State the positive claim; if the rejected alternative matters, give it its own clause with the evidence.
- No elliptical comparison that leaves the reader to fill in the predicate or the amount ("Gemma says that the problem is unsolvable; Qwen often does"). Say what each one does and how often, from the counts ("before nearly every weakening", "before about half"), and check the quantifier against every condition it covers.
- Don't deny what no reader would assume ("so no outcome needs a judge"), and don't single out an incidental property that the argument does not use ("and with an optimal planner it is a shortest one").
- Prefer the natural verb to a coined phrasal one: a formalization "encodes" a constraint or "omits" it; not "writes the requirement in", "leaves it out", "the guarantee covers what the formalization says".
- Don't use a vague noun where a specific one exists ("a large part that..." : say what the part is, for example "most options").

These rules hold in every section. When the user corrects a phrasing in one place, look for the same problem in the rest of the paper and fix it there too.

## Terminology
- Keep "model" for language models (Harry, 2026-12-04). The word is overloaded, so don't use it for the formal artifact a formalizer writes or for anything else: say "formal language", "representation", "formalization", "program" and so on ("its formalization rules out every unsafe plan", not "its planning model ..."). Introduce the setup with the lab's established term "formalizer", as the lab's earlier abstracts do ("Language models are used as formalizers: the model writes a problem in a formal language such as PDDL, and a solver solves it").
- No hyphen in "language model" when it modifies a noun ("language model planning", "language model reviewers"), and prefer a phrasing that avoids the compound.
- Use one term per concept. If two words mean the same thing (for example "prose" and "reasoning trace"), pick one. When a term is renamed, change it everywhere, including figures, tables, captions and the appendix.
- Define every term and abbreviation before using it. Don't abbreviate in the introduction; define the abbreviation in the body before its first use. A term the paper coins (for example "inherit") must be introduced explicitly.
- Check each technical term against how experts in that field use it (for example, imagine readers from the programming-languages community). Name the concept rather than the tool, and mention the tool once.
- Give the categories of a taxonomy or ontology parallel, self-describing names (for example components of the same object, or Existence vs. Extent).
- Avoid label collisions: don't use similar labels for different kinds of things (for example hypothesis "H2" and ontology node "A2") in the same passage.
- Choose a word for what it claims. A formalization, label or answer that is correct by construction is the "ground truth"; "reference" only says that something is compared against and does not imply that it is correct. Keep "reference" for what other work compares with.
- Names the paper gives to its conditions, messages or settings (for example Demand, Exit) are set apart typographically (small capitals through one macro), the same way in the text, tables, captions and figure labels. Don't add a sentence that explains the typography (Harry, 2026-12-04). Where the same word is meant in its everyday sense, use another phrase ("a request for a plan"), so that a styled name always means the condition.

## Related Work
From Harry's guide (December 2025):
- In a 4-page short paper, related work is usually folded into the introduction's first two paragraphs. In a long paper it is its own section, built on a literature review (search tools such as AI2 Asta help).
- First choose a few areas to survey, and structure the section by them. For faithful chain-of-thought, for example: LLMs on symbolic problems (math, symbolic reasoning); LLM code generation and program synthesis; hallucination and faithfulness.
- In each area, balance (1) what a lay reader needs to know to understand the contribution, which includes papers with clearly different contributions, and (2) how the closest work differs from ours, which includes papers that are substantially similar.
- As a rule of thumb, a long paper has at least 30 citations here.

## Datasets and constructions
- Use plain, customary words for the pieces of a design: "criteria" (one word for all of them, not "window", "conditions" and "requirements"), "dataset" (not "family"), "solver" (not "portfolio"; say once, in the appendix, that several solvers are run and the best answer counts).
- Name a thing for what it is: a reduction we apply ourselves is the "oracle reduction", not a "prose reduction".
- Every concept introduced (for example core, bulk, decoy, trap) is defined where it is introduced and comes back in the results. If one would not come back, don't introduce it.
- Don't state what an earlier sentence already implies ("the optimum follows from the construction" after "a planted optimal solution").
- When a paper has several datasets, say what each one is for: the property that sets it apart and the question only it can answer (for example, a prune that takes no argument, one that takes a single comparison, one that takes several steps). The reader must see that each is needed, not that there are simply more of them.
- Don't measure or discuss how well people would do, and don't list a missing human baseline as a limitation, unless the paper's claim is about people. Harry's position (2026-11-22): solving the problem is solving the problem.
- Before the per-dataset paragraphs, one sentence says that several datasets are built and on what principle they differ; fold dataset-specific properties into each dataset's paragraph rather than into a separate closing paragraph.
- A citation next to our own dataset must say what is borrowed (the task type), so the reader does not think the dataset already existed.
- Phrase what a design element does precisely ("so that a model that reduces carelessly loses the optimum", not "so that unsound decisions show up in the score").
- Define any everyday word used in a special sense ("prose" for a model's natural-language reasoning) at first use.

## Setup and methods
- Present settings in unison, as the design, even if the research decided them one after another. Don't call a setting "second", "additional" or "follow-up" ("the second language") unless the order itself matters. Say, for example, that each dataset is posed in two formal languages; where the difference matters, group them by a property that holds (declarative vs. imperative), never by the order they were added.
- State design choices up front, with their motivation (for example, what makes a formal language suitable for a task). Don't present a design choice as a confound or an apology, and don't introduce distinctions the study doesn't use (for example a "first" and "second" language).
- Use the field's word for each object and keep it apart from the others: a "solution" is what satisfies the problem (an optimal solution, part of the solution); an "answer" is what a model or solver returns in a run.
- Write a dataset's name the same way every time it is the referent, in the font and casing it was introduced with.
- Name datasets for their role (a wide comparison set, a held-out set), never by number ("Planning-1", "Planning-2"), and say in one sentence why there is more than one. If a set has no role of its own in the main text, leave it to the appendix.
- Introduce an outcome label in a plain clause ("the model either declares the problem unsolvable or uses up its calls"), not as a parenthesis after a noun ("end with a declaration (declares)").
- If something is declared out of scope, stop there. Don't add in the next sentence that one such thing is recorded anyway; put that where it is used.
- Describe a procedure in general terms when it applies to every dataset and tool ("compiles or runs the program on the instance data"), not through one dataset or one solver.
- Don't deny what no reader would assume ("a script, not a judge").
- Don't repeat in a later sentence what an earlier paragraph of the same section already said (for example, which conditions the second language covers).
- Introduce an added setting as part of the study ("We additionally study iterative and agentic formalizers"), not as "two small tests".
- Every measure or setting named in the setup must be used by name in the results; check this, and rename one side if the names differ ("reduction-only" against "stated reduction").
- Run-in headings in one section are parallel noun phrases ("Decisions.", "Formal languages.", "Criteria on the test sets."), not sentences.
- Justify each method in one clause (for example, an LLM judge because labeling this many traces by hand or by script is infeasible).
- A heading names what its paragraph is about.
- Keep only what a reader needs to follow the findings; put detailed designs in the appendix. When moving a detail there, leave one sentence in the main text that says how it is done.
- Describe everything the model is given in one place, before the roles and the metrics: every part of the input (for example the task description and the request) and every variation of each. A reader must not meet a part of the input for the first time in a later paragraph.
- Call the model's input by a precise word ("instructions", "description"), not "text".
- Give the reason for every variant where it is introduced, and show how it differs from its neighbour with its actual wording (for example a note that restates a fact: say what it tests and quote it).
- When a defined term has a different form in each role or system (for example a precaution that a direct planner takes and a formalizer encodes as a precondition), say what it is for each.
- Leave controls and secondary variants that only one result uses out of the design section; introduce each in a clause where that result is reported.
- Don't give the sizes of development sets or other bookkeeping counts in the main text; they belong in the appendix.
- Call the measured quantities "Metrics", and discuss roles and models together when both are short.

## Results
- Results and discussion go in one section, organized by research question (RQ1, RQ2, ...), unless one table holds all the results and every discussion hinges on it (Harry's guide). An RQ about performance is answered with results that compare the methods; an RQ about a behavior (for example, does the method reduce hallucination?) is answered with an analysis. Give both quantitative evidence (how many) and qualitative evidence (examples). Anything that does not help answer an RQ has no place in the paper.
- Discuss every part of the paper's framework or ontology in the results, not only the headline parts.
- Each finding paragraph opens with one sentence that states the finding and closes with one sentence of take-home message: what the finding means and whether the behavior is desirable (for example, by default models are largely unable to help the solver with the blowup of the search space, which is undesirable). Lead with overall performance before the finer findings that explain it.
- Open the results with what the reader needs and nothing else. Don't use a split or subset name that was not defined earlier ("the test sets", "the decoy-binding set"); either define it in the setup or leave it out.
- Every noun in the results must have been introduced: a tool ("the checker") is named where it is first described; a quantity is named in full ("the percentage of readable programs", not "the share").
- Report only findings that are clean, significant and well supported. A finding that holds for one model or one case ("recognition is necessary for Gemma's weakening, but the level matters beyond it") goes to the appendix; a results section with many small findings hides the strong ones (Harry, 2026-12-04).
- No "Further results" subsection in the main text. If the reader cannot tell why a result is needed, it belongs in the appendix completely.
- Write a heading with complete expressions: "a model still weakens after recognizing the problem as unsolvable", not "a model weakens after its own 'no'" (no to what?), and not an abstract noun for something the reader has not been shown ("the order of the messages holds", "a stated verdict moves the outcome").
- The sentences under a heading must be the evidence for that heading. If the paragraph mainly introduces another dataset or setting, say in the heading what that dataset shows.
- Use space gained from cutting findings for qualitative evidence: a figure of a real run for a main finding, and quotes that show the behavior.
- A finding's heading must be understood on its own. Prefer the intuitive wording even when it is slightly less exact ("the obvious prune" over "the prune the task shows"), and state the exact version in the text.
- Say what a condition does, not that it "works" ("allowing 'no solution' prevents weakening").
- Use one verb per action. If "prune" is the term, don't also write "drop", "leave out", "rule out", "decline" or "lose" for the same thing.
- If a result is undesirable, the heading and the sentence must say why (a model that solves the instance with its own code has bypassed formalization). If that cannot be said briefly, keep it out of the heading.
- Italicize a term once, where it is defined, and only if the paper keeps using it as a term. Don't italicize ordinary descriptive phrases.
- Frame a negative result as a property of the system studied, not of our attempts. Write "the models are unable to find X in every setting we study", never "nothing we tried makes them find X", which invites the thought that we did not try hard enough. The message is the hidden weakness and the caution it implies for researchers.
- Close the results with one short summary paragraph that states the paper's single take-home message: what we want the system to do, that it does not, under every intervention tried, and what follows if that stays true. Check it against every finding before writing it, and qualify it where a finding is an exception.
- State a claim at one strength everywhere. If the introduction says "at least 83%", the results "usually" and the conclusion "almost always", a reviewer will hold the paper to the strongest one; check the abstract, introduction, headings, summary and conclusion against each other.
- Report a control with what it is compared to, and report every model's direction: if an effect goes the other way for one model, the prose says so and does not leave it to the table.
- Word a robustness check as what it shows ("the contrast holds with 16 calls"), not as "nothing changes" when the counts move.
- Surface striking or anomalous numbers and explain them. If the cause is a mistake or an artifact, say so in one sentence.
- Every number comes from a script over the current results. After results change, sweep the text for stale numbers and claims.
- Open the results with at most two sentences that point to the main figure; no account of how results are reported, which runs they come from or how many predictions held. The main paper communicates findings and take-home messages; how the experiments were run belongs in the appendix.
- Don't split one finding by model ("two models do X" and then "the other models do Y"). State one message (the models differ widely and fall into these categories of behavior) and say which model is in which category.
- Name models consistently: where open models are called by name, call the closed model by name too, not "the frontier model".
- Keep about two or three findings per research question. Move the less important ones to the appendix (one sentence may stay), and use the space for a figure of real examples (what the models wrote or said) that shows the behaviors behind the numbers.

## Figures
- Visualization has priority over the number of findings (Harry, 2026-12-05). When a section has many findings, move the less important ones to the appendix and give the space to figures. Besides the quantitative plots, include qualitative figures: real instances with what each system wrote or said, chosen to show each category of behavior, generated from the stored outputs with the quotes verbatim.
- Figure 1 is a diagram, not a block of text: draw the scene or pipeline with shapes, arrows and color, and keep the text in it to labels and short real excerpts.
- When a figure shows only some of the models, add the others for the conditions they were run on, marked as partial, or say in the caption why they are absent.
- Draw figures from real instances or results, never made-up ones.
- A paper that is dense in text and tables is harder to read. Readers take the message from figures first, so check whether a styled figure would get it across better: typically a diagram of the setup on the first page and one figure that shows the main results at a glance. Add one only where it clearly improves readability, and keep the full numbers in a table. A useful guide, though not absolute (Ziyang Li, via Harry): about one figure per page.
- Put Figure 1 on the first page. It should exemplify the core design with a real instance, and show exactly what is given to the system, what happens at each step, and what comes out. Explain anything a reader would wonder about (for example, why a message is sent twice).
- When the task, its variants and the setups take paragraphs of dense description, draw them in one compact figure from real instances and cut the text it replaces. Make it complementary to Figure 1 (Figure 1 shows a run; this one shows the inputs) and in the same style.
- Prefer a drawn diagram (boxes, arrows, color for the states that matter) to a box of text. Use the same color for the same meaning across figures.
- In a caption or figure, leave out model names, instance IDs and other labels that mean nothing to the reader; say that the example is from real data. Make sure the caption states the situation exactly (for example, the formalization starts faithful and is no longer faithful at the end).
- A results figure shows each case of the design in its own panel, with values printed on the marks, so the main contrast is visible without reading the text.
- When a new figure has to fit a full paper, say what was moved to the appendix to make room.
- Make text legible at print size (about 7 pt): size the figure at its real printed width (column or text width) instead of shrinking a larger one.
- Have the figure script check that labels do not overflow their boxes, and look at the rendered figure (render it to PNG and view it) before rebuilding the paper.
- Discuss every figure and panel in the text. A panel that isn't important becomes a sentence in the text instead.
- Match the figure's size to how much it shows: a figure with little information is single-column. Merge figures when that works, but keep a way to fall back.
- Choose the chart type for the data (for example, not a line chart with two x ticks; a dumbbell plot instead). Show groups in separate panels rather than averaging them when averaging hides an exception.
- A concept figure (an ontology, a pipeline) shows only the concept; metrics belong elsewhere.
- Examples in a figure lead with a positive ("yes") case in a consistent "e.g." format; add a "no" case where it helps. Examples in the text match the figure's.
- Diagrams: no redundant arrows or arrow labels; arrows aligned and ending at box edges; elements aligned; whitespace used, not wasted. Convey length with an annotation ("hundreds or thousands of tokens") instead of repeated blocks.

## Tables
- Keep columns consistent across rows; explain any empty cell in the caption.
- Drop columns that are constant; put the constant in the caption.
- No overflow, and no labels left over from an earlier design (for example "held out").

## Citations and BibTeX
- Take BibTeX from the ACL Anthology or from the conference or journal's own page. Use arXiv only as a last resort, when no published version exists. Never write a BibTeX entry from memory.
- Before citing a paper, especially a survey, for a specific point, check that it actually covers that point.
- Cite every named model, tool and dataset; leave no `TODO cite` behind. When the user names a version of a paper to cite, use that one.
- A named system is cited where its name first appears, which may be a table, a caption or a figure that comes before the first mention in the text. A citation in the introduction that does not give the name does not count.

## Concision
- Merge paragraphs that do one job; shorten sections that run long (halving is often right).
- Cut rhetorical lead-ins ("The division of labor is the point:"), forward pointers that add nothing ("X is studied separately in §6"), and paragraphs that don't support a claim.
- Save space with run-in headings (`\paragraph{}`), and don't bold inline items such as model names.

## Page limit
- Before sending a PDF, remove short last lines: no paragraph, caption or run-in heading in the main text may end in a line of only a few words. Reword until it ends on a fuller line, in figures' wrapped text as well, then recheck the page boundary.
- Once the paper is at the limit, check after every build where the main text ends (a script over the PDF, not by eye), and that Figure 1 is still on the first page.
- An edit that adds lines needs a matching trim. Look first for paragraphs that end on a very short line; tightening one phrase there recovers a whole line without losing content. A whole sentence or table that has to move goes to the appendix with one sentence left behind.
- Use the whole limit. The main text ends on the last line of the last allowed page, and Limitations starts at the top of the next one (for an 8-page paper, on page 9). If the main text is short, add substance, not padding: move back analyses that sit in the appendix and concern a setting or figure of the main text, give the numbers for cases that were only summarized, then tighten sentences to land on the boundary. Leave only the remaining detail in the appendix, so that no numbers are repeated.
- Report every trim made to stay within the limit, and which of them removed content.

## Renaming a term
- Rename in one pass across the text, captions, table headers and the appendix; check that no instance is left in the PDF.
- Check the new word against its other uses in the paper and reword any collision.
- Say what was not renamed (code, data fields, a dashboard, older notes).

## AI-writing audit
- When asked to remove AI-sounding writing, run the detector or checklist first. If it finds the text clean, make only the edits that are justified, show them, and say that a wholesale rephrase is not warranted; rewording clean text risks consistency.
- Findings are run-in bold headings on the same line as their text, without numbers.
- Don't let a paragraph or caption end on a line of only a few words: reword it so the last line is gone or fuller. Check this on the built PDF, with a script.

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

## Rules that came from one paper
Apply these when the same situation arises; they are examples of the principles above, not rules for every paper.
- If a dataset hides an insight the system is expected to find, say how that insight can be found, as a general recipe plus the concrete steps per dataset. We built the data, so we can state this.
- Name the categories of the design (for example core, bulk, decoy) or the dataset's own objects (key, cart), not both in the same discussion.
- Use a loaded word only in its usual sense. "Heuristic" suggests a principled rule; if the behavior is arbitrary, say "ad hoc rule" and give an example.
- If the design names an expected behavior for one kind of decision (the sound prune), name it for the other kinds too (the sound commitment).
- When two technical nouns sit close together ("reduction", "prune", "commitment"), make their relation explicit once and then use the more specific one wherever it applies.
- Don't define or italicize a word whose ordinary meaning already fits ("sound").
- Say what makes a benchmark hard in the same sentence that introduces it (both baselines fail on it), not only what it contains.
- In an introduction, no talk of abstract objects the reader has not met ("the set of answers the solver can return"); say the concrete thing ("shrink the solver's search space").

## Preprints and sharing
- On request, provide a PDF that rebuilds on demand for inspection, or an Overleaf zip of the source. Before overwriting an Overleaf project, check its History for edits made there.
- arXiv package: strip comments, include the `.bbl`, and check the processed page count against the local build.
- On arXiv, go through every step up to the final Submit, then stop so the user can check. Click Submit only when the user says to.
