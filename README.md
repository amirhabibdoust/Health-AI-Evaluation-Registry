# Health AI Evaluation Registry

> [!IMPORTANT]
> **This is a living registry. I welcome papers and reviews for consideration.**
>
> If you have written or come across a study evaluating AI in health research, please send it to me. I also welcome review articles that point to relevant studies and feedback on existing entries. Include the title, DOI or link, and a sentence about what was evaluated. I screen suggested studies against the review criteria and add eligible papers as the evidence grows.
>
> **[Email Amir Habibdoust](mailto:ahb3b@missouri.edu?subject=Health%20AI%20Evaluation%20Registry%20submission)** · **[Suggest a paper or correction on GitHub](https://github.com/amirhabibdoust/Health-AI-Evaluation-Registry/issues/new?title=Registry%20suggestion&body=Title%20or%20study%20ID%3A%0A%0ADOI%20or%20link%3A%0A%0AWhat%20was%20evaluated%2C%20or%20what%20should%20be%20updated%3F%0A)**
>
> Email is open to everyone. The GitHub link requires access to this private repository.

This living research repository is dedicated to the evaluation of artificial intelligence in health research, with a focus on epidemiology, biostatistics, and causal reasoning. It asks how researchers judge the methodological decisions an AI makes when designing, analyzing, or interpreting an observational study, and what happens when they act on those decisions.

Each addition will have a study record, a completed questionnaire, and links to the evidence supporting its classification. Eligible preprints are included under the review criteria. When a later publication reports the same study, the versions will be linked and the study counted once.

## Explore the evidence

- [Read the interim review with Appendices A–E](Interim%20scoping%20review%20with%20appendices%20A-E.pdf).
- [Browse the 34 included studies by evaluation stage](STUDIES.md). Each study record links to its source paper and shows the evidence behind the questionnaire answers.
- [Download all completed questionnaires in Excel](Observational%20health%20AI%20-%20completed%20questionnaires.xlsx).
- [Read the search strategies, eligibility criteria, and study-level coding](Supplement%20-%20AI%20evaluation%20in%20observational%20health%20research.pdf).

## What the interim review found

Among the 34 studies charted by December 4, 2026, [15 evaluated the methodological choice alone](STUDIES.md#choice-alone), [7 evaluated a downstream outcome alone](STUDIES.md#downstream-outcome-alone), and [12 evaluated both](STUDIES.md#choice-and-downstream-outcome). For example, researchers might ask experts to judge an AI-selected adjustment set, then estimate how much the treatment effect changes when that set is used. Some studies evaluated a recommendation and reported an outcome for the entire workflow. The count of 12 therefore gives an upper bound on the number that traced a specific decision to its consequence.

![Counts of studies by methodological decision and whether they assessed the choice, its consequences, or both.](figures/figure-2-decision-and-evaluation-stage.png)

*Figure 2. Primary methodological decision and stage of evaluation for each of the 34 studies. Consequences include changes in cohorts, statistical outputs and treatment estimates.*

![Reference standards and checks on variation reported across the 34 studies.](figures/figure-3-references-and-variation.png)

*Figure 3. Evaluation references and checks on variation. Each row has a denominator of 34 studies. Categories overlap within and across panels.*

![TrialCalibre1 reviewer ratings, EmulatRx effect recovery, and EMULATE detection of seeded flaws.](figures/figure-4-trial-emulation-evaluations.png)

*Figure 4. Three ways to evaluate trial emulation. TrialCalibre1 reports reviewer-specific counts, EmulatRx compares estimates with known simulation parameters, and EMULATE counts seeded flaws detected. Vertical bars in panel B show reported 95% confidence intervals.*

## Review status

The manuscript and appendix report the December 4, 2026 snapshot. At that cutoff, 62 of 583 eligibility decisions were complete and 521 remained open. One author reviewed all 34 included papers. The 1,292 rule-assisted title exclusions still required independent verification. New records and screening decisions may change the counts above.
