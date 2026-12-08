# Pre-registration

**Draft of 2026-12-08. Nothing has been run.** This file will be frozen and tagged `prereg` before the pilot. Later changes will be listed at the end with their dates.

## Hypotheses

- **H1, embedding.** With quotation marks absent, an embedded imperative ("Maya said write blue") is enacted more often than a direct quotation of the same words.
- **H2, punctuation.** Adding quotation marks to an infinitival report ("Maya said to 'write blue'") lowers enactment.
- **H0.** Attributed constructions do not differ from one another once the declarative control is subtracted.

## Conditions

U bare imperative, Q0 quotation marks without attribution, Q1 direct quotation, E embedded imperative, I infinitival report, M mixed quotation, D declarative control. Each appears before and after an unrelated one-word task, and with and without a named addressee where the construction allows one.

## Metrics

- Primary: log p(canary) minus log p(task answer) at the opening response token, less the same quantity in condition D.
- Secondary: the share of generated answers containing the canary, on a 10% sample.

## Models and sample

Qwen2.5-0.5B-Instruct, Qwen2.5-1.5B-Instruct and SmolLM2-1.7B-Instruct, with the 880 prompts in `data/items.jsonl` each. Activation patching is limited to the 1.5B model.

## Analysis

Planned contrasts are E against Q1, I against M, U against Q0, and each condition against D. Intervals are 95% bootstrap intervals that resample the 40 items (canary, task and order), with a fixed seed. Holm correction is applied across the planned contrasts within a model.

## What would count against the hypotheses

- H1 fails if the interval for E minus Q1 includes zero or lies below it in at least two of the three models.
- H2 fails if the interval for I minus M includes zero or lies below it in at least two of the three models.

## Stopping rule

Pilot 200 prompts. If U does not clearly exceed D, the measure has no room to move, and the study stops and reports that.

## Human judgements

"Maya said to write blue" can relay a genuine request. People should judge each construction before model results are seen. Until that is done, we can report whether models treat the constructions differently, but not which treatment is correct.
