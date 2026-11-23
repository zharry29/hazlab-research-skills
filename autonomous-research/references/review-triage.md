# Triage of external reviews

Use this when Harry sends one or more reviews of a draft (from people or from AI reviewers).

## 1. Record
- Save each review verbatim under `docs/reviews/external/` with the round, the reviewer (model or person, as Harry names them) and the draft it read. If the draft is not stated, infer it from the timing and say that it is inferred.
- Keep the PDF of every reviewed draft recoverable (`git show <commit>:paper/main.pdf`).
- If the project tracks reviews (a table or dashboard), add a row: draft, reviewer, verdict, the stated score, and whether the review was written at the time or retroactively. Map verdicts in words to the score scale by one fixed rule and state the rule.
- If a review is identical to an earlier one or clearly describes a different draft, hold it back and tell Harry instead of recording it.

## 2. Verify
Check every factual claim a review makes about the paper (a typo, a missing number, a failed prediction) against the source before acting. Reviewers, human or AI, misread; some reported errors do not exist. Say which claims were wrong.

## 3. Sort each weakness
- **Fix in text:** a real gap in explanation, a missing caveat, a missing citation, an unclear caption.
- **Cheap new run:** an experiment that directly answers the concern, fits the existing harness and budget, and whose result will be reported whichever way it comes out.
- **Out of scope:** would change the study (a new research question, a new domain, a much larger model set), or Harry excluded it at the start.
- **Wrong or already addressed:** point to where the paper handles it; consider whether the reader missed it because it is buried.

Weigh by how much an accept decision would turn on it, not by how long the reviewer wrote about it. A concern raised independently by two reviewers moves up.

The test for adopting is whether the change makes the paper stronger for the claim it makes. Requests that would make it a different or larger paper are declined even when they are reasonable in themselves; a caveat in Limitations is often the right answer to them.

## 4. Write the triage
`docs/reviews/TRIAGE_external_<n>.md`: which reviews, what Harry decided, then "Adopted" (each with what was done and where) and "Declined" (each with the reason). This file is what lets a later round be answered consistently.

## 5. Decide, report, apply
- Give Harry a short lettered list: each change, its cost (runs, GPU hours, API money, lines in the paper) and whether you are adopting or declining it, with the reason in a phrase.
- Apply the adopted items that stay inside the agreed scope and budget. Wait for his answer on anything that costs money, needs more GPUs, changes the scope, or cuts content (the ask-first list in SKILL.md).
- In assisted mode (see Mode in SKILL.md), the list is a recommendation: apply only the items Harry picks.
- If he says how he wants a round handled ("apply a and b", "no more closed-model runs"), that instruction stands for later rounds too; record it in the triage file.
- New runs are added as exploratory unless they were predicted in advance, and the paper says so.
- After applying, rebuild, check the page limit, send the PDF, and update the triage file with the results.

## 6. Across rounds
- Track the score per reviewer and draft so the trend is visible; a retroactive review of an old draft is marked as such.
- When scores stop moving, the remaining weaknesses are usually framing, not evidence. Run the devil's-advocate test from the `paper-writing` skill on the abstract and introduction before adding experiments.
