# Did the DeepEval pass rate really change?

[![Demo](https://github.com/orridian/osel-deepeval-demo/actions/workflows/demo.yml/badge.svg)](https://github.com/orridian/osel-deepeval-demo/actions/workflows/demo.yml)

Compare two saved DeepEval test runs, test by test. It uses [osel](https://github.com/orridian/osel), which runs on your computer: no account, no API key, no telemetry.

> The answers are **simulated** by `make_data.py`. The two result files are real output of DeepEval 4.3.7 on those answers, with a text match as the metric, so no model was called.

## Run it

You need Python 3.10 or newer.

```bash
git clone https://github.com/orridian/osel-deepeval-demo
cd osel-deepeval-demo
python -m venv .venv
source .venv/bin/activate        # Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**1. Import both test runs.**

```bash
osel import deepeval results_old.json -o a.json
osel import deepeval results_new.json -o b.json
```

**2. Compare them.**

```bash
osel compare a.json b.json --paired-method auto
```

**3. Use it as a gate. It fails here, because the paired 95% interval is entirely below zero.**

```bash
osel check --baseline a.json --current b.json --require-ci --paired-method auto
```

## Use your own results

Set `DEEPEVAL_RESULTS_FOLDER`, run your tests before and after a change, and import the two files. `run_eval.py` shows how these two were made; it needs `pip install deepeval`.

Problems or questions: [osel issues](https://github.com/orridian/osel/issues).
Security problems: use GitHub's private vulnerability reporting on the osel repository.
