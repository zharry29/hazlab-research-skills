# Framing the paper

## Abstract

Preserve the author's reasoning from one sentence to the next. Harry's five components are jobs for the abstract to do. A sentence can do two jobs. Check the current venue guidance before imposing a length or sentence count.

1. **Problem and stakes.** Establish who does what and why. Give the obstacle that motivates the study. If the intervention creates a second risk that the paper discovers, let the final finding reveal it.
2. **Gap.** Say what prior work actually did and what that leaves open. Use the same verbs to ask what this study investigates. Check the closest work before making a claim about the field.
3. **Contribution.** Explain what the design lets us distinguish or measure. A count of datasets, a benchmark name or a list of components alone cannot do that.
4. **Outcome.** Give the most informative answer to each main research question in words already introduced. State the condition and the behavior. Retain exceptions that change the claim. Reserve detailed breakdowns and secondary checks for Results.
5. **Outlook.** End with the concrete consequence, warning or next question supported by the evidence. If the last finding already shows what can go wrong, stop there. Delete a generic lesson that could close many papers unchanged.

**Numbers must earn their place.** Can someone who has read only the preceding sentences interpret the quantity, comparison and scope? “On one test, accuracy rose from A to B” leaves the reader wondering what the test establishes. Give the scientific pattern here and the measurements where the reader can evaluate them. A self-explanatory magnitude that changes the interpretation can stay.

**Check the verbs.** A premise, an inference and a decision convey different information. A suggested action, an implemented action and its consequence are different observations. Check “only”, “reliably”, “cannot” and “always” against every alternative, including appendix results. If less information sometimes suffices, “may fail until…” can express the observed failure without claiming universal necessity.

**Read in isolation.** Hide the title and the rest of the paper. Check every noun for a referent. Introduce the concrete action before any unfamiliar label. Test even a parenthetical example against the paper's own counterexamples. Omit procedures the finding already makes clear. Keep the implication. Use no citations or references to later sections. Mark missing results with a visible `\todo{}` in working drafts.

## Introduction

Expand the argument of the abstract. A reader should understand and be able to assess the conclusions from the introduction alone. Give each paragraph one job and let the reasoning determine the number of paragraphs.

- **Stakes.** Establish the approach, cite a relevant survey and make the obstacle concrete. An example can expose a tempting shortcut and the case where it fails. Use Figure 1 to show the example. Explain the inference the reader should draw without narrating the diagram.
- **Gap.** Cite the closest work and say what it did and what its evaluation cannot tell us. Check literature notes and comparison tables before asserting novelty. Reserve the full comparison for Related Work.
- **Design.** Explain what the system receives, what the experimenter varies and what is measured. Motivate each central comparison. Introduce a variant in a short clause where needed. Give the models and scope needed to judge the claims. Leave the full inventory to Methods.
- **Findings.** Close with one connected paragraph. Answer the RQs in order, tagging them in passing if useful. Let one answer motivate the next question. Include the strongest one or two findings per RQ and enough context to understand the evidence. Return to the example if it gives the consequence meaning. Avoid a list of questions, bold miniature headings or a series of one-sentence paragraphs. End on the same scientific implication as the abstract.

Read the paragraph aloud without its RQ tags. If it falls apart, supply the missing logical connection. If a reader must turn to a later figure, table or the appendix to understand a claim, give the essential detail here or narrow the claim.

## Related Work
From Harry's guide (December 2025):
- In a 4-page short paper, related work is usually folded into the introduction's first two paragraphs. In a long paper it is its own section, built on a literature review (search tools such as AI2 Asta help).
- First choose a few areas to survey, and structure the section by them. For faithful chain-of-thought, for example: LLMs on symbolic problems (math, symbolic reasoning); LLM code generation and program synthesis; hallucination and faithfulness.
- In each area, balance (1) what a lay reader needs to know to understand the contribution, which includes papers with clearly different contributions, and (2) how the closest work differs from ours, which includes papers that are substantially similar.
- As a rule of thumb, a long paper has at least 30 citations here.
- Allocate space jointly with the introduction. Keep enough context for readers outside the area and a substantive comparison with the closest work. Remove repeated background first. A target section break is a layout preference for that paper.

## Conclusion

Start with what we learned. Draw the connection between the key findings and explain what they change about how a system should be built, used or evaluated. Motivate a concrete next experiment from an unresolved limitation. What would it test, and what outcome would matter? One developed paragraph usually suffices. Keep the claims within the evidence. End on the implication or future work. Leave out new results, generic calls for more research and pointers to the appendix.

## Examples of applying the checks

A safety paper might open with the promise that a solver guarantees a plan satisfies the specified constraints. A concrete hazard makes the qualification matter. If the system translating the request omits a safety constraint, the solver can return a plan that harms someone. An introduction can show the omitted constraint in Figure 1, explain why tests of direct planners leave this risk open and compare the two approaches on the same requests. A conclusion can then motivate testing whether checking constraints against the request prevents the observed harm. Each section advances the same argument.

Suppose a classifier improves when given a rule on some inputs and corrects many remaining errors after seeing a worked example. “Examples outperform rules on Dataset B” requires the reader to know what B represents. “Some errors persist even after the classifier receives the correct rule. A worked example corrects many of these errors” conveys the finding. A stronger explanation such as “examples help when rules are ambiguous” needs evidence isolating ambiguity. Report the named datasets, measured differences and exceptions in Results.
