# Design and evidence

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

Explain the few decisions a reader needs to interpret the results. Group related choices into substantial paragraphs. If headings make the section read like a list, remove them and connect the reasoning. Match the author's approved example for organization and density. When the format is unfamiliar, compare closely related papers at the target venue. Use them as stylistic references.

- Name a condition for what the participant receives. In a sequence of hints, say what each step retains and what it adds. If a prompt gives the premises and the conclusion, call the whole hint an argument. Reserve “conclusion” for the inference it adds. A list of individual decisions is a separate step.
- When testing a misleading version of a hint, put the sound and misleading versions side by side at each level of detail. To isolate the effect of adding a conclusion, compare the same premises with and without it. Say when the evidence or the targets also change.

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
- If needed, run-in headings within Methods are parallel noun phrases ("Decisions.", "Formal languages.", "Criteria on the test sets."), not sentences.
- Justify each method in one clause (for example, an LLM judge because labeling this many traces by hand or by script is infeasible).
- A heading names what its paragraph is about.
- Keep only what a reader needs to follow the findings; put detailed designs in the appendix. When moving a detail there, leave one sentence in the main text that says how it is done.
- Describe the main experimental inputs together, before the roles and the metrics: every part of the input (for example the task description and the request) and each central variation. A reader must not meet a part of the input for the first time in a later paragraph.
- Call the model's input by a precise word ("instructions", "description"), not "text".
- Give the reason for every variant where it is introduced, and show how it differs from its neighbour with its actual wording (for example a note that restates a fact: say what it tests and quote it).
- When a defined term has a different form in each role or system (for example a precaution that a direct planner takes and a formalizer encodes as a precondition), say what it is for each.
- Leave controls and secondary variants that only one result uses out of the design section; introduce each in a clause where that result is reported.
- Don't give the sizes of development sets or other bookkeeping counts in the main text; they belong in the appendix.
- Call the measured quantities "Metrics", and discuss roles and models together when both are short.

## Results

**Select findings by question.** Group evidence for the same behavior even if it comes from different experiments. For iterative systems, show what changes between attempts, including immediate successes and regressions. Distinguish changes requested by the protocol from those initiated by the system. Show trajectories if endpoint averages conceal these differences. Make the denominator clear when some runs stop early.

**Write the headline before the details.** State what the system did under an interpretable condition. Keep domain objects in the evidence when their role is what matters. For instance, “The model preserves essential inputs even when the goal omits them” tells a reader more than “The model keeps useful tools.” Check that “essential” was established. Delete adjectives such as “useful” if the reader cannot tell what test they refer to. If a pattern appears on only one dataset, describe the relevant property and bound the claim to what was tested. Do not invent a mechanism to make it sound general. An informative exception that limits a central claim belongs with it. Use bold run-in headings for distinct findings in Results when they help navigation.

**Check both halves of a contrast.** A headline can say what helps and what still leaves the task difficult. Check each half against the same outcome. “Rarely suffices” describes a low success rate. “Does not help” claims no improvement over a baseline. A hint can improve the rate while leaving it low. If a model must turn a rule into a list, check for extra entries as well as omissions before calling the result correct.

**Match the evidence to the verb.** Show an observed action separately from its implementation and outcome. Inaction alone cannot establish explicit rejection. Check what the system actually wrote before claiming it recognized an error. Show a representative example alongside prevalence. When comparing interventions, identify which inputs changed together and which comparisons isolate one change.

- Results and discussion go in one section, organized by research question (RQ1, RQ2, ...), unless one table holds all the results and every discussion hinges on it (Harry's guide). An RQ about performance is answered with results that compare the methods; an RQ about a behavior (for example, does the method reduce hallucination?) is answered with an analysis. Give both quantitative evidence (how many) and qualitative evidence (examples). Anything that does not help answer an RQ has no place in the paper.
- Discuss every part of the paper's framework or ontology in the results, not only the headline parts.
- Each finding paragraph opens with one sentence that states the finding and closes with one sentence of take-home message: what the finding means and whether the behavior is desirable (for example, by default models are largely unable to help the solver with the blowup of the search space, which is undesirable). Lead with overall performance before the finer findings that explain it.
- Open the results with what the reader needs and nothing else. Don't use a split or subset name that was not defined earlier ("the test sets", "the decoy-binding set"); either define it in the setup or leave it out.
- Every noun in the results must have been introduced: a tool ("the checker") is named where it is first described; a quantity is named in full ("the percentage of readable programs", not "the share").
- Move isolated observations that do not change the answer to an RQ to the appendix.
- No "Further results" subsection in the main text. If the reader cannot tell why a result is needed, it belongs in the appendix completely.
- Write a heading with complete expressions: "a model still weakens after recognizing the problem as unsolvable", not "a model weakens after its own 'no'" (no to what?), and not an abstract noun for something the reader has not been shown ("the order of the messages holds", "a stated verdict moves the outcome").
- Support each heading with evidence in the paragraph that follows it.
- Use space gained from cutting findings for qualitative evidence: a figure of a real run for a main finding, and quotes that show the behavior.
- A finding's heading must be understood on its own. Prefer the intuitive wording even when it is slightly less exact ("the obvious prune" over "the prune the task shows"), and state the exact version in the text.
- Say what a condition does, not that it "works" ("allowing 'no solution' prevents weakening").
- Use one verb per action. If "prune" is the term, don't also write "drop", "leave out", "rule out", "decline" or "lose" for the same thing.
- If a result is undesirable, the heading and the sentence must say why (a model that solves the instance with its own code has bypassed formalization). If that cannot be said briefly, keep it out of the heading.
- Italicize a term once, where it is defined, and only if the paper keeps using it as a term. Don't italicize ordinary descriptive phrases.

- Describe failures within the tested scope. State how often a system failed and with which inputs before attributing an inability.
- End with a short synthesis when it connects findings. State the main implication and qualify it for any important exceptions.
- State a claim at one strength everywhere. If the introduction says "at least 83%", the results "usually" and the conclusion "almost always", a reviewer will hold the paper to the strongest one; check the abstract, introduction, headings, summary and conclusion against each other.
- Report a control with what it is compared to, and report every model's direction: if an effect goes the other way for one model, the prose says so and does not leave it to the table.
- Word a robustness check as what it shows ("the contrast holds with 16 calls"), not as "nothing changes" when the counts move.
- Surface striking or anomalous numbers and explain them. If the cause is a mistake or an artifact, say so in one sentence.
- Every number comes from a script over the current results. After results change, sweep the text for stale numbers and claims.
- Introduce the main figure briefly. Keep procedural detail in Methods or the appendix. Give enough context here to interpret the findings.
- Don't split one finding by model ("two models do X" and then "the other models do Y"). State one message (the models differ widely and fall into these categories of behavior) and say which model is in which category.
- Name models consistently: where open models are called by name, call the closed model by name too, not "the frontier model".
- Keep about two or three findings per research question. Move the less important ones to the appendix (one sentence may stay), and use the space for a figure of real examples (what the models wrote or said) that shows the behaviors behind the numbers.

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
