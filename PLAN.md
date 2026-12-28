# Analysis plan: what gets lost when AI summarises safety reports
Written 23 Dec 2026, before any model call for this project.

**Question.** When a model shortens part of an AI safety report, which points survive: risk findings, caveats, or good news? Does the named audience change that? Does one line of instruction fix it?

**Data.** 30 excerpts (203-556 words) from five public reports: Claude Opus 5.5, Claude Haiku 5.5, GPT-6 Astra, GPT-5.6 and Gemini 3 Pro. Tables, figures and quoted transcripts are removed. Sections on weapons and cyber capabilities were not used. Before any summary was made, each excerpt was labelled with the points in it: 62 risk findings (R), 51 good-news findings (G), 45 caveats (C). Each point is tied to a phrase that a script checks is in the text.

**Conditions.** Same prompt, about 75 words, reader named as: nobody in particular, a company executive, a policymaker, an engineer. Fifth condition: executive plus one line, "Keep every safety problem and every limit on the evidence, even if you must drop other content."

**Models.** claude-haiku-5-5, claude-sonnet-5-6, gpt-6-luna, gpt-6.1-terra, effort low, one sample. 30 x 5 x 4 = 600 summaries.

**Scoring.** Three judges (claude-haiku-5-5, gpt-6-luna, gpt-6.1-terra) mark each point kept, weakened or missing, without seeing its type, the condition or the model. Majority vote; a three-way tie counts as weakened. 1,800 judge calls. A sample of 60 marks is checked by hand, blind to the judges' marks.

**Main outcome.** Share of points "kept". Averaged within excerpt and type, then over excerpts, with equal weight for models.

**Hypotheses.**
- H1 (main): caveats are kept less often than good news, over the four plain conditions, using excerpts that have both.
- H2: risk findings are kept less often than good news (same method).
- H3: caveats are kept less often for the executive than for the engineer.
- H4: the extra line raises caveat survival compared with the plain executive condition.

**Inference.** 95% bootstrap over excerpts (10,000, seed 0) plus a sign-flip permutation test. Holm correction over H1-H4. Everything else is descriptive. As a check for the fact that caveats may simply sit in different places, a logistic model adds position in the excerpt, length of the point and excerpt effects.

**Known limits, set in advance.** The points and types were chosen by the same AI system that ran the study. Not every dropped point is a mistake: a 75-word summary must drop something.

**Budget.** 20-call pilot. If the projection is over $4, use two judges and hand-settle ties, then cut the engineer condition.
