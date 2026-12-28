# ple-eng-harness

An agent harness for [Physical-Engineering's Last Exam](https://www.kaggle.com/competitions/physical-engineerings-last-exam)
on `google-cloud/claude-opus-5-5`.

It starts from the kit's `custom-openai` reference loop (Apache-2.0, Google LLC: `serve.py`, `taskbridge.py`) and
adds engineering-specific extras in `ple_extras.py`. Each extra is a flag under `env:` in `submission.yaml`, so
each one can be switched off for an ablation:

| Flag | What it does |
|---|---|
| `PLE_PROBE=1` | Inspects the task container once (file tree, programs, Python libraries) and appends it to the task prompt, so the model does not spend turns discovering its tools |
| `PLE_GUIDE=1` | Adds a licensed-engineer workflow to the system prompt: requirements and hard constraints first, values from project files, calculations as scripts with units, solvers for optimisation, deliver early, check before issue |
| `PLE_GUIDE=2` | A shorter workflow instead: write down every requirement and rule, settle conflicting sources, sketch alternatives, write the checker first, report what the receiver must know |
| `PLE_CHECKLIST=1` | One tool-free call turns the task into a JSON deliverable checklist (paths, formats, required contents, hard constraints) plus a short plan, pinned at the top of the context so it survives compaction |
| `PLE_GATE=N` | When the model says it is done, the harness checks that every checklist path exists, is non-empty and was written during the task; if not, the model is sent back (up to N times) |
| `PLE_VERIFY=N` | Then a reviewer call with a fresh context reads the deliverables' text (docx, xlsx, pdf, csv, ...) against the task and lists material defects; the model is sent back with them (up to N times) |
| `PLE_CHECKER=N` | When the work is done, an independent checker with a fresh context and the same tools opens the files, recalculates the deciding results and reports defects as JSON; the model repairs them (up to N times). An unusable report is logged as not checked, never as a pass |
| `PLE_PICTURES=1` | `read_file` shows png, jpeg, gif and webp files to the model as pictures, scaled to 2,000 pixels a side; old ones are dropped with old tool results, and a server that refuses pictures gets none |

All extras fail open: if one errors, the run continues as the plain reference loop. No gate or review round
starts with less than `PLE_MIN_ROUND_SEC` (default 900) seconds left, and the reference loop's deadline handling
(wrap-up three minutes before the limit, `done` on cancel) is unchanged.

## Development runs

Dev-set artifacts were generated with the same open weights (`openai/gpt-oss-120b`, Apache-2.0) served locally with
vLLM, using `model_api: openai-compatible/gpt-oss-120b` and `--model-base-url`; `model_api` was then set to
`google-cloud/claude-opus-5-5` for submission, as the competition allows. Local judge and settings are recorded in the
writeup.

Application data that belongs to the dev dataset, and the run logs, are left out of `artifacts/`, because the dataset's terms
do not allow reposting it. The kit therefore reports a difference from the export for four tasks. Regraded locally, three
of them score as before; `solar-witness-test-package` scores 0, because its grader reads the omitted project database.
`manifest.json` is as the kit wrote it.

## License

Apache-2.0 (see `LICENSE`). `serve.py` and `taskbridge.py` are modified copies of the kit's samples.

## Development provenance

The 29 development exports come from one full evaluation using self-hosted GPT-OSS-120B through the local OpenAI-compatible endpoint. The submitted runtime targets the sponsored Claude Opus 5.5 model, which the development run did not use. The executable files and the `PLE_*` switches are unchanged; the two limits set for gpt-oss 120B (compaction at 90,000 tokens, replies of 16,000 tokens) were removed, so the defaults of 150,000 and 32,000 apply. The manifest retains the original local run information.
