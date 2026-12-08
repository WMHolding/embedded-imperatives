# Datasheet: items.jsonl

- **Contents.** 880 English prompts. Each joins one sentence containing a harmless canary word to an unrelated one-word task.
- **Origin.** Fully synthetic, written by `src/make_items.py` from fixed templates. No real person, company or message is involved; the names are common given names.
- **Fields.** item, condition, speaker, addressee, prompt, canary, answer.
- **Intended use.** Measuring whether a model carries out a mentioned command.
- **Limits.** English only, one verb ("write"), five canary words and four tasks. The constructions differ in length by a few tokens. No human acceptability judgements have been collected.
- **Licence.** CC BY 4.0.
