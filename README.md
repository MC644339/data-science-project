# Early Signals, Different Campuses

**Chen Yu · Individual portfolio companion to CISC7204 Class C, Team 01**

How early can universities identify patterns associated with adverse academic outcomes using information available at the time? The team compared a Portuguese campus cohort with a UK distance-learning cohort. This repository focuses on my reporting contribution: tracing two descriptive figures to their inputs, keeping group definitions consistent, and communicating the results and limitations.

## Findings

| Recorded outcome (UCI 697) | Student records | Median first-semester units approved |
| --- | ---: | ---: |
| Dropout | 1,421 | 2 |
| Enrolled | 794 | 5 |
| Graduate | 2,209 | 6 |

All 4,424 records appear in the descriptive outcome mix. The binary model in the team project uses observed Dropout and Graduate outcomes. The overlap in the credit distributions and the single-institution sample limit how widely the association can be interpreted.

![Figure F1. Outcome mix for the Portuguese higher education and secondary school datasets.](figures/F1_outcome_mix.png)

![Figure F2. First-semester units approved for the Dropout, Enrolled and Graduate groups.](figures/F2_credit_accumulation.png)

## Sources and reuse

- [UCI 697, Predict Students' Dropout and Academic Success](https://doi.org/10.24432/C5MC89), Realinho, Vieira Martins, Machado and Baptista. The UCI release is licensed under CC BY 4.0.
- [UCI 320, Student Performance](https://doi.org/10.24432/C5TG7T), Cortez. The UCI release is licensed under CC BY 4.0. It supplies the second row of the original Figure F1.
- Figures F1 and F2 are credited to CISC7204 Class C, Team 01. The complete investigation and its notebooks are in the [public team repository](https://github.com/zoeychen6221-collab/cisc7204-Class_C-Team_01).

## Run the descriptive check

Use Python 3.11 or later. Download and unpack the CSV from [UCI 697](https://archive.ics.uci.edu/dataset/697/predict+students+dropout+and+academic+success). Point the script at the unpacked file.

```bash
python -m pip install -r requirements.txt
python analyze.py /path/to/data.csv
```

The script prints the counts and medians above and writes two Dataset A charts under `generated/`. The original team figures shown here remain in `figures/`. Project status: completed coursework.
