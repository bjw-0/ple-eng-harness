# ple-eng-harness

An agent harness for [Physical-Engineering's Last Exam](https://www.kaggle.com/competitions/physical-engineerings-last-exam)
on `google-cloud/gpt-oss-120b`.

It starts from the kit's `custom-openai` reference loop (Apache-2.0, Google LLC: `serve.py`, `taskbridge.py`) and
adds engineering-specific extras in `ple_extras.py`. Each extra is a flag under `env:` in `submission.yaml`, so
each one can be switched off for an ablation:

| Flag | What it does |
|---|---|
| `PLE_PROBE=1` | Inspects the task container once (file tree, programs, Python libraries) and appends it to the task prompt, so the model does not spend turns discovering its tools |
| `PLE_GUIDE=1` | Adds a licensed-engineer workflow to the system prompt: requirements and hard constraints first, values from project files, calculations as scripts with units, solvers for optimisation, deliver early, check before issue |
| `PLE_CHECKLIST=1` | One tool-free call turns the task into a JSON deliverable checklist (paths, formats, required contents, hard constraints) plus a short plan, pinned at the top of the context so it survives compaction |
| `PLE_GATE=N` | When the model says it is done, the harness checks that every checklist path exists, is non-empty and was written during the task; if not, the model is sent back (up to N times) |
| `PLE_VERIFY=N` | Then a reviewer call with a fresh context reads the deliverables' text (docx, xlsx, pdf, csv, ...) against the task and lists material defects; the model is sent back with them (up to N times) |

All extras fail open: if one errors, the run continues as the plain reference loop. No gate or review round
starts with less than `PLE_MIN_ROUND_SEC` (default 900) seconds left, and the reference loop's deadline handling
(wrap-up three minutes before the limit, `done` on cancel) is unchanged.

## Development runs

Dev-set artifacts were generated with the same open weights (`openai/gpt-oss-120b`, Apache-2.0) served locally with
vLLM, using `model_api: openai-compatible/gpt-oss-120b` and `--model-base-url`; `model_api` was then set to
`google-cloud/gpt-oss-120b` for submission, as the competition allows. Local judge and settings are recorded in the
writeup.

## License

Apache-2.0 (see `LICENSE`). `serve.py` and `taskbridge.py` are modified copies of the kit's samples.

## Development provenance

The 29 development exports come from one full evaluation using self-hosted GPT-OSS-120B through the local OpenAI-compatible endpoint. The submitted runtime targets the sponsored Google Cloud GPT-OSS-120B model. The executable files and runtime flags are unchanged. The manifest retains the original local run information.
