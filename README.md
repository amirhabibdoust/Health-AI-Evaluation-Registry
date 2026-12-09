# Health AI Evaluation Registry

## About the Health AI Evaluation Registry

The Health AI Evaluation Registry brings together research on how AI systems are evaluated in **epidemiology, biostatistics, and causal inference**. Its purpose is to help researchers understand what an AI system was asked to do, how its work was checked, and what the evidence tells us about when its outputs can be trusted.

Evaluation matters in these fields because analytical choices shape the evidence used to make health decisions. When researchers compare two treatments, for example, an AI system might help decide who enters the study, when follow-up begins, or which differences between patients require adjustment. A small change in any of those decisions can alter the estimated benefits or harms of treatment. A result can look plausible even when the analysis answers a different question from the one researchers intended to ask.

The registry begins with a scoping review of **AI agents making methodological decisions in observational health research**. For each study, it documents the decision the agent made, how researchers evaluated it, and whether they examined its effect on the resulting analysis. The registry will grow as new studies are published.

> [!IMPORTANT]
> **This is a living registry. I welcome papers and reviews for consideration.**
>
> If you have written or come across a study evaluating AI in health research, please send it to me. I also welcome review articles that point to relevant studies and feedback on existing entries. Include the title, DOI or link, and a sentence about what was evaluated. I screen suggested studies against the review criteria and add eligible papers as the evidence grows.
>
> **[Email Amir Habibdoust](mailto:ahb3b@missouri.edu?subject=Health%20AI%20Evaluation%20Registry%20submission)** · **[Suggest a paper or correction on GitHub](https://github.com/amirhabibdoust/Health-AI-Evaluation-Registry/issues/new?title=Registry%20suggestion&body=Title%20or%20study%20ID%3A%0A%0ADOI%20or%20link%3A%0A%0AWhat%20was%20evaluated%2C%20or%20what%20should%20be%20updated%3F%0A)**
>

## Evaluating agentic AI in epidemiology and biostatistics

This scoping review examines methodological decisions that AI agents made within observational health analyses or simulations of those analyses. Eligible studies implemented an agent-directed action and evaluated the decision, its consequences, or both. Eligible preprints are included. Linked versions count once.

## Manuscript and evidence

- **Manuscript** · [PDF](Agentic%20AI%20in%20epidemiology%20and%20biostatistics.pdf) · [Word](Agentic%20AI%20in%20epidemiology%20and%20biostatistics.docx)
- **Supplementary appendix A–F** · [PDF](Agentic%20AI%20in%20epidemiology%20and%20biostatistics%20-%20supplement.pdf) · [Word](Agentic%20AI%20in%20epidemiology%20and%20biostatistics%20-%20supplement.docx)
- [Study index and source papers](STUDIES.md) · [Completed questionnaires (Excel)](Observational%20health%20AI%20-%20completed%20questionnaires.xlsx) · [Record-level reasons for exclusion](PRISMA-exclusion-reasons.csv)

## Study selection and findings

Searches of PubMed, Europe PMC, OpenAlex and arXiv identified 4,534 records. After removal of 1,050 duplicates and 13 linked versions, 3,471 records were screened. Title and abstract screening excluded 3,269 records and linked 18 further versions. Of 184 records advanced, two reports were not retrieved and 157 records were excluded at eligibility assessment. Of the 25 remaining studies, 12 did not meet the agentic criterion. The review includes **13 studies**.

Seven studies evaluated both the decision and its consequences, four evaluated consequences alone, and two evaluated the decision alone. The review used a single reviewer and adopted the agentic criterion after examining candidate studies. The appendix documents these decisions.

![Selection of the 13 included studies.](figures/figure-1-study-selection.png)

*Figure 1. Selection of the 13 included studies.*

![Primary application of each included study.](figures/figure-2-applications.png)

*Figure 2. Primary application of each included study.*

![Evaluation references and variation checks. Categories overlap.](figures/figure-3-references-and-variation.png)

*Figure 3. Evaluation references and variation checks. Categories overlap.*

![TrialCalibre1 reviewer ratings and human and agent hazard ratios, EmulatRx simulated effects, and AERO mortality estimates.](figures/figure-4-trial-emulation-evaluations.png)

*Figure 4. TrialCalibre1 reviewer ratings and human and agent hazard ratios, EmulatRx simulated effects, and AERO mortality estimates.*
