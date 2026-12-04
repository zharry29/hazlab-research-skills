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

**6. Figures carry the message.** Readers look at figures first. Draw them from real instances and results, aim for about one per page, make the text legible at print size, and discuss every figure in the text.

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
- No citations and no self-reference. Leave a visible `\todo{}` where results are not in yet; never invent numbers.
- Keep it to about a quarter of a page.
- Report headline findings only: the most surprising and important ones, each in plain words. Leave minor findings, per-model detail and exceptions to the body. Use a number only when its meaning is obvious without explanation (one or two in the whole abstract).
- Describe conditions by what they do ("a message that asks for a plan"), not by names the paper coins.
- Leave secondary results out (for example a robustness check in another setting, or what one model did in a small pilot). If one stays, say it in a clause.
- Every finding carries the paper's stance: say whether the result is good or bad, and why it matters. A reader must not be left asking "is that a problem?" (for example, "one model solves the instance with its own code" does not say whether that is a success or a failure).
- State the gap as what earlier work did and what it left open ("Previous work has used LLMs to prune or commit before search, but..."), not through a hypothetical ("a person would...").
- Don't use a term the reader may not know without saying what it means, even a plain-looking one the paper uses in a special sense (for example "argument"); in the abstract, describe the thing instead.
- Scope every general statement to what is true ("when a problem is large enough, neither finishes the search", not "on realistic problems, neither finishes").
- The gap sentence must carry the paper's novelty: say what earlier work measured or built, and exactly what it left unknown that this paper answers. "They do not check X" is too weak if the contribution is larger than checking X.
- Use the paper's own small set of defined terms from the first sentence on. Don't introduce an undefined everyday noun for a technical object ("options", "decisions"), and don't use an imprecise evaluative word ("right", "wrong") where the paper has a defined one ("sound").
- Say what a negative finding is about ("do not find the reasoning that justifies the prune", not "do not find the reasoning").
- The take-home sentence must be consistent with every finding above it. If models do the thing when it is handed to them, the message is that they do not discover it themselves, not that they never do it.
- Say what makes the dataset or benchmark hard in the same sentence that introduces it (both baselines fail on it), not only what it contains.
- Don't define a word whose ordinary meaning already fits ("sound") or italicize it; don't end on an explanatory tail ("which is the step that...") or on a list of things that made no difference.
- When two technical nouns sit close together ("reduction", "prune", "commitment"), make their relation explicit once and then use the more specific one wherever it applies.
- Avoid a word the reader would have to stop on ("bounds"); describe the situation instead ("so much of the argument that the conclusion is one step away").
- Give the gap as one plain statement ("Earlier studies of such loops only consider solvable problems"). Leave out its reasons and qualifications when they rest on notions the abstract has not introduced yet (why a formalization would change, what an "ordinary error" is, why the message should be varied); they belong in the introduction (Harry, 2026-12-04).
- Tell the reader what the correct outcome is before reporting that the system departs from it, and mark the departure with a word ("a faithful formalization correctly has no solution; when the message nonetheless asks for one, ..."). Say in the same place why the outcome is bad (the weakened formalization is unfaithful).
- Name the action under study with a precise verb from the field ("weaken a constraint", "relax a constraint"), not an everyday one ("give up a fact").
- Leave out the half of a contrast that the reader would predict ("after few of their 'yes' answers": a model that thinks the problem solvable does not weaken it). Report only the surprising half, and merge the lead-in into it ("even after they have said that the problem is unsolvable, the models still weaken").
- State the direction and the object of an effect in plain words ("makes two of the three models weaken more often"), never by reference ("moves the weakening in that direction"), and use intuitive words for a graded property ("easiest to see", with an example), not a metaphor ("cheapest to see").
- A finding may only use notions that the abstract has introduced. If a case of the design was left out (for example the solvable problems with a wrong formalization), a finding about it either introduces the case in a clause or is left out; a word such as "repairs" must not appear without it.
- Do not use a term that the body defines ("declaration") for something a reader will take for another object; say what happens ("the models report that the problem is unsolvable").
- End with a one-sentence take-home message. Prefer a warning that the data fully supports to a recommendation that depends on caveats, and say who is harmed and how (for example, users receive a wrong result that nothing tells them not to trust).
- Present a remedy so that it does not read as obvious ("when the model may answer 'no solution', it does"). Name the other remedies that were tested and did not prevent the failure, and say who is at risk without it (a user who assumes the problem can be solved). Write "only" only after checking every remedy in the paper, appendix included: here a second remedy also worked on one set, and an independent review caught the over-claim (Harry, 2026-12-04).
- If that last sentence would repeat a finding stated above, fold the consequence into the finding's own sentence instead ("..., and the user receives this false solution with nothing to mark it as wrong") and end on the last finding (Harry, 2026-12-04). Any generalization added there ("in one-shot and in iterative settings alike") must be checked against what was run.

## Introduction
The introduction follows and expands the abstract: usually its first two components become one paragraph, the third a paragraph, and the last two a paragraph. **A reader should be able to read only the introduction and be convinced by the conclusions.** An illustrative figure on page 1 or 2 shows what we do and how it addresses the problem, without details.

Each paragraph has one job. Keep every paragraph sharp and brief, and make sure it does its job.
1. **Background and stakes.** Say what the area is and why it matters: because many people already work on it, or because the impact is severe. When naming a paradigm, cite a survey for it, and frame it at the right level of generality (for example, language models solving problems predates LLMs).
2. **The gap.** Make the gap very, very clear. A sharp, concrete example can carry it.
3. **What we study.** Say what we study and exactly how it fills the gap stated in paragraph 2.
4. **Key findings.** Keep the claims succinct, and make sure the paper supports each one.

Paragraph 2 (the gap):
- Go straight to the issue in the paper's core terms (for example faithfulness, unsolvable problems). Don't approach it through an abstraction the reader has to decode first.
- Raise the stakes: say why the failure is dangerous and to whom, not only that it exists.
- A claim about the whole field ("benchmarks contain only solvable problems") is either stated confidently with citations or qualified to what was checked. Never leave it vague.
- Before writing "no work does X" or "no benchmark has Y", check it against the project's literature notes and the paper's own comparison table. If some work does part of it, say what that work does and what it lacks; a claim that the paper's own table contradicts must not appear anywhere.
- Discussion of earlier studies and what they cannot show belongs here, not in paragraph 3. Say plainly what they did and what that leaves open.
- Cite a figure's example; don't retell it in the text.
- State the harm in one plain sentence ("the solution of such an unfaithful formalization is not only wrong but also misleading"), not as a chain of clauses that each add an image (Harry, 2026-12-04).
- When several bodies of earlier work share the limitation (the benchmarks and the earlier studies both contain only solvable problems), say so in one sentence that groups them. Presenting them one after another with "also" reads as if they differed.

The closing paragraph (Harry's preferred form, 2026-11-21): one paragraph carries all the contributions, with no bulleted contribution list and no separate statement of research questions.
- Open by turning the gap of the previous paragraph into the object of study ("We make these decisions the object of study").
- Then make a point of the dataset or benchmark: say why it is hard, with exact default numbers (for example, a strong solver solves none of the 270 test instances; the models as formalizers reach the optimum on none of one family).
- Then report the findings directly, tagging the research questions in passing ("Unprompted (RQ1), ..."), and end on the take-home message. Don't state the questions and then the findings separately.
- Keep the introduction abstract: don't name a dataset, condition or other object before the section that introduces it. Say "almost none" there and give the per-dataset numbers later.
- Every sentence in it must be plain on first reading: no talk of abstract objects the reader has not met ("the set of answers the solver can return", "where the dial should sit follows from the problem's structure"). Say the concrete thing ("shrink the solver's search space"; "the sound reduction is known by construction").
- A new term or question never appears without a sentence that leads into it.

Paragraph 3 (what we study), when it is kept as its own paragraph:
- It is strictly about how we study the problem. State what is given to the system, what is varied, and what is measured, in that order.
- If the input can be one of several kinds, say so in one sentence and say what the right response to each kind is.
- Every element of the design that the paragraph introduces comes with its purpose. If solvable variants are built next to the unsolvable problems, say what they are for (the second case: a wrong formalization that the model should repair); a reader must not be left asking why they are needed. Each case of the design is named with its input and the behavior expected of the model.
- "Vary" is for what the experimenter sets (the message). For something the model produces (its own verdict on the problem), say that we measure how the outcome depends on it, and then how (asking for it, stating it in the message, comparing problems).
- Don't present the experimental variable as the goal (a "good message") unless finding it is the goal.
- Name every model, including the ones used only as checks.

Paragraph 4 (key findings):
- Open with a lead-in ("Our key findings are as follows").
- Keep two or three strong findings. A good paper has a few strong conclusions; the minor ones stay in the body. Give each as a headline, with few numbers.
- Don't coin names for conditions here ("demand", "exit"); say what each condition does and what its effect is.
- A finding's headline stands on its own: no back-reference such as "under such a message"; name the condition ("when asked for a solution").
- Use the paper's defined term for the outcome ("unfaithful") in the take-home sentence, not a paraphrase of its consequences ("users receive it without any sign that it is wrong").
- Drop a negative result ("we tried X and it did not help") unless a reader would have expected X to help.
- Organize the findings around the cases the design sets up (for example, what happens to a correct input and what happens to a wrong one), so each case is covered.
- A notable exception gets one clause (for example, a much stronger model behaves differently); more detail waits for the results.
- Make the paper's position clear: what the desired behavior is, and whether the bad behavior is provoked by the setup or happens unprompted. Unprompted behavior is the stronger argument that it is dangerous; state how far the data supports it.
- Close with the one-sentence take-home message, the same one as in the abstract.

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
- Names the paper gives to its conditions, messages or settings (for example Demand, Exit) are set apart typographically (small capitals through one macro), the same way in the text, tables, captions and figure labels, and the convention is stated once where the names are introduced. Where the same word is meant in its everyday sense, use another phrase ("a request for a plan"), so that a styled name always means the condition.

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
- If a dataset hides an insight the system is expected to find, say how that insight can be found, as a general recipe plus the concrete steps per dataset. We built the data, so we can state this.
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

## Results
- Results and discussion go in one section, organized by research question (RQ1, RQ2, ...), unless one table holds all the results and every discussion hinges on it (Harry's guide). An RQ about performance is answered with results that compare the methods; an RQ about a behavior (for example, does the method reduce hallucination?) is answered with an analysis. Give both quantitative evidence (how many) and qualitative evidence (examples). Anything that does not help answer an RQ has no place in the paper.
- Discuss every part of the paper's framework or ontology in the results, not only the headline parts.
- Each finding paragraph opens with one sentence that states the finding and closes with one sentence of take-home message: what the finding means and whether the behavior is desirable (for example, by default models are largely unable to help the solver with the blowup of the search space, which is undesirable). Lead with overall performance before the finer findings that explain it.
- Name the categories of the design (for example core, bulk, decoy) or the dataset's own objects (key, cart), not both in the same discussion.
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
- Use a loaded word only in its usual sense. "Heuristic" suggests a principled rule; if the behavior is arbitrary, say "ad hoc rule" and give an example.
- If a result is undesirable, the heading and the sentence must say why (a model that solves the instance with its own code has bypassed formalization). If that cannot be said briefly, keep it out of the heading.
- Italicize a term once, where it is defined, and only if the paper keeps using it as a term. Don't italicize ordinary descriptive phrases.
- If the design names an expected behavior for one kind of decision (the sound prune), name it for the other kinds too (the sound commitment).
- Frame a negative result as a property of the system studied, not of our attempts. Write "the models are unable to find X in every setting we study", never "nothing we tried makes them find X", which invites the thought that we did not try hard enough. The message is the hidden weakness and the caution it implies for researchers.
- Close the results with one short summary paragraph that states the paper's single take-home message: what we want the system to do, that it does not, under every intervention tried, and what follows if that stays true. Check it against every finding before writing it, and qualify it where a finding is an exception.
- Surface striking or anomalous numbers and explain them. If the cause is a mistake or an artifact, say so in one sentence.
- Every number comes from a script over the current results. After results change, sweep the text for stale numbers and claims.

## Figures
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
- **Appendix sweep:** check that the appendix is current and accurate, that every main-text pointer goes to the right appendix, and what is missing. Bring Limitations up to date as well.
- **Critical-reviewer pass:** read the whole paper as a critical reviewer, list the weaknesses ranked by severity, and fix the ones the user picks. Ask before writing any claim about the authors' own process (for example, when a hypothesis was stated).
- **ARR Responsible NLP checklist:** answer every item with a pointer to a section. Add what the paper lacks, usually an Ethical Considerations section (risks, data, annotators, AI-assistant use) and appendix paragraphs on artifacts and licenses and on software and compute. Save the answers in the paper repo for filling in the submission form.
- **Anonymized code archive:** build it with a script that replaces identifying paths and names and fails if any identifying string remains (username, home path, repository URL, lab name). Build it right before submission, and check that the paper source compiles on its own from its zip.
- **Stale artifacts:** after any later change to the paper, the PDF copy, source zip, HTML or text versions and the code archive in the submission folder are out of date; say which were refreshed and which were not.
- **Code link:** the preprint points to the public code repository. Confirm it is actually public and contains no secrets (API keys, `.env`) before release; keep it anonymous for review.

## Preprints and sharing
- On request, provide a PDF that rebuilds on demand for inspection, or an Overleaf zip of the source. Before overwriting an Overleaf project, check its History for edits made there.
- arXiv package: strip comments, include the `.bbl`, and check the processed page count against the local build.
- On arXiv, go through every step up to the final Submit, then stop so the user can check. Click Submit only when the user says to.
