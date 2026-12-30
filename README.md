# What gets lost when AI summarises safety reports

**AI summaries of safety reports keep the good news and drop the caveats.**

Many people meet an AI safety report only through a summary. We asked four AI models to shorten 30 excerpts from five public reports, and checked which points survived.

[Read the paper (PDF)](paper/lost_in_summary.pdf). Haiku and Sonnet are Anthropic's Claude models. Luna and Terra are OpenAI's GPT models.

## Limits on the evidence are lost most

Good news was kept 91% of the time, safety problems 73%, and limits on the evidence only 56%. A limit is a sentence such as "the results are not perfectly comparable across models".

<img src="figures/fig1_what_survives.png" alt="Limits on the evidence are lost most" width="680">

*Dark blue means that the summary kept the point. Light blue means that it was made vague. Grey means that it is gone.*

## One extra line brings most of them back

We asked the models to keep every safety problem and every limit. For an executive reader, limits kept rose from 52% to 87%. Naming the reader did little on its own.

<img src="figures/fig2_readers.png" alt="One extra line brings most of them back" width="680">

*The green dots are limits on the evidence. Compare the last two rows.*

## The line has a cost

Summaries got about 10% longer, and Haiku more often stated limits or problems that the source did not support.

## Limits

30 excerpts, one summary length, and the points were chosen and labelled by Claude. No person has checked them.

## What is here

- `paper/`: the paper and the script that builds it
- `PLAN.md`: hypotheses and analysis, written before any model call (not registered with an outside service)
- `CHANGES.md`: everything added after that
- `data/`: the excerpts and labelled points
- `cache/`: every model reply with its prompt and cost
- `results/`: summaries, marks and analysis

## Run it

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python run.py main 3.8
python analyze.py
python second_opinion.py
python hand_check.py
python unsupported.py
python figures.py
python paper/build.py
```

This uses the saved replies, so it needs no API keys. The full report texts are kept out of git.

## Disclosure

Claude, an AI model made by Anthropic, chose the excerpts, wrote the labels, code, analysis and first draft of the paper under the author's direction. Two of the four models tested, and two of the five reports, are Claude's.

<!-- series -->
## More from this series

- [Apples and oranges](https://github.com/VishnuR23/apples-and-oranges): AI models rarely fall for unfair safety comparisons, except when a person was helping
- [What the approve button doesn't say](https://github.com/VishnuR23/approve-button): Claude agents mention side effects before you approve, unless eight actions share two sentences
- [One trader, one fake price](https://github.com/VishnuR23/fake-market-price): One small fake trade still moves AI forecasts part of the way
- ["Minor clarifications"](https://github.com/VishnuR23/minor-clarifications): AI models spot a weakened safety promise, but a short summary may not mention it
- [Does a model go easier on its own lab?](https://github.com/VishnuR23/own-lab-leniency): No sign that AI models go easier on the company that made them
- [Poisoned at the paste](https://github.com/VishnuR23/poisoned-paste): Pasting someone else's message into a request can put an attacker's step in an agent's plan
- [The price of letting agents look around](https://github.com/VishnuR23/price-of-looking): Agents can look inside your own files almost for free, and leaks come from steps that reach outside
- [Reviewing in bulk](https://github.com/VishnuR23/reviewing-in-bulk): An AI can check 100 actions in one call about as well as one by one, but 400 is risky
- [Right claim, missing evidence](https://github.com/VishnuR23/right-claim-wrong-evidence): AI readers catch wrong evidence every time, but may miss evidence that leaves a detail out
- [Same incident, three laws](https://github.com/VishnuR23/same-incident-three-laws): With the legal text AI models agree on what to report, and from memory they often don't
- [Ten other wordings](https://github.com/VishnuR23/ten-other-wordings): Our findings survived new questions, but not all of them survived reworded evidence
- [The warning that never reaches you](https://github.com/VishnuR23/warning-never-reaches): When a helper agent reports something suspicious, the lead agent may not tell you
- [Zero out of twenty](https://github.com/VishnuR23/zero-of-twenty): AI models know that "no failures in 20 tries" proves little
