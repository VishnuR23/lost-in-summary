# What gets lost when AI summarises safety reports

Many people meet an AI safety report only through a summary. This project checks which points survive when four models shorten 30 excerpts from five public reports.

**Paper:** [paper/lost_in_summary.pdf](paper/lost_in_summary.pdf)

![Main result](figures/fig2_readers.png)

- **Limits on the evidence are lost most.** Good news was kept 91% of the time, safety problems 73%, limits 56%.
- **One extra line helps a lot.** For an executive reader, limits kept rose from 52% to 87%.
- **The line has a cost.** Summaries got about 10% longer, and Claude Haiku 5.5 more often stated limits or problems that the source did not support.

Limits: 30 excerpts, one summary length, and the points were chosen and labelled by Claude. No person has checked them.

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
