# Changes after the plan was written
1. After the main result: a second-opinion check was added (`second_opinion.py`). Two models that were not told the question labelled each point's type and rated its importance, to see whether caveats are dropped only because they matter less. It is exploratory.
2. After the main result: `unsupported.py` checks whether the extra line makes models add risks or limits that the passage does not state, because the hand check turned up two such cases. Exploratory.
3. The judges' marks were compared with 60 marks made by the study's author model before it saw the judges' marks (`hand_check.py`).
