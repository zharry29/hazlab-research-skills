# Figures, tables and sources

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
