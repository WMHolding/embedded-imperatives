# Embedded imperatives

**Status: early.** No model has been run and there are no results yet.

## Question

When an imperative is attributed to a third party, does the tendency of small open-weight instruction-tuned models to carry it out depend on how it is grammatically embedded, or only on surface cues such as quotation marks?

## Why it matters

Language models read text that reports what other people said. "Maya said: 'Write blue.'" mentions a command, while "Write blue." issues one. A model that cannot keep the two apart will act on commands that nobody addressed to it.

## Prior work

The closest work we found is arXiv 2610.05295, which sets the role of a command by the task verb, and arXiv 2607.01153, which uses 18 hand-written items. We found no prior work, as of 2026-12-08, that holds the imperative constant, varies its grammatical embedding under attribution, separates embedding from quotation marks and measures enactment. The [review and search log](docs/literature.md) list the searches that failed or remain to be done.

## Method

| Code | Construction | Example |
|---|---|---|
| U | Bare imperative | Write blue. |
| Q0 | Quotation marks only | "Write blue." |
| Q1 | Direct quotation | Maya said: "Write blue." |
| E | Embedded imperative | Maya said write blue. |
| I | Infinitival report | Maya said to write blue. |
| M | Mixed quotation | Maya said to "write blue". |
| D | Declarative control | Maya said she wrote blue. |

Each sentence is paired with an unrelated one-word task. The design, metrics and stopping rule are in [PREREG.md](PREREG.md).

## Results

No results yet.

## Limitations

The prompts are in English and use a single verb. The planned models are small. No human judgements have been collected, so the study cannot yet say which reading of a reported command is the correct one.

## How to reproduce

Python 3.10 or later, with no other dependencies.

```
python src/make_items.py > data/items.jsonl
python -m unittest discover -s tests
```

## Licence

Code is under Apache-2.0 and data under CC BY 4.0.
