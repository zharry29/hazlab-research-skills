# Language and terminology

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
- Define every term and abbreviation before using it. Avoid unfamiliar abbreviations in the introduction. Define any necessary abbreviation independently of the abstract. A term the paper coins (for example "inherit") must be introduced explicitly.
- Check each technical term against how experts in that field use it (for example, imagine readers from the programming-languages community). Name the concept rather than the tool, and mention the tool once.
- Give the categories of a taxonomy or ontology parallel, self-describing names (for example components of the same object, or Existence vs. Extent).
- Avoid label collisions: don't use similar labels for different kinds of things (for example hypothesis "H2" and ontology node "A2") in the same passage.
- Choose a word for what it claims. A formalization, label or answer that is correct by construction is the "ground truth"; "reference" only says that something is compared against and does not imply that it is correct. Keep "reference" for what other work compares with.
- Names the paper gives to its conditions, messages or settings (for example Demand, Exit) are set apart typographically (small capitals through one macro), the same way in the text, tables, captions and figure labels. Don't add a sentence that explains the typography (Harry, 2026-12-04). Where the same word is meant in its everyday sense, use another phrase ("a request for a plan"), so that a styled name always means the condition.
- Start with the author's established terms. Keep distinct parts of one argument, such as its premises and conclusion, under the same name. Introducing a synonym such as “advice” for one condition can suggest the study changed a second variable. Preserve verbatim prompts and quotations.

## Concision
- Merge paragraphs that do one job; shorten sections that run long (halving is often right).
- Cut rhetorical lead-ins ("The division of labor is the point:"), forward pointers that add nothing ("X is studied separately in §6"), and paragraphs that don't support a claim.
- Reserve run-in headings for distinct units that benefit from navigation, particularly findings in Results. Avoid strings of small, labeled paragraphs in the introduction and methods. Do not bold inline model names.

## Renaming a term
- Rename in one pass across the text, captions, table headers and the appendix; check that no instance is left in the PDF.
- Check the new word against its other uses in the paper and reword any collision.
- Say what was not renamed (code, data fields, a dashboard, older notes).

## AI-writing audit
- When asked to remove AI-sounding writing, run the detector or checklist first. If it finds the text clean, make only the edits that are justified, show them, and say that a wholesale rephrase is not warranted; rewording clean text risks consistency.
