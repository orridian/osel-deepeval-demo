"""Runs DeepEval on saved answers. The metric is an exact text match, so no judge model and no API key is needed.

  python run_eval.py answers_old.json results-old
"""

import json
import os
import sys

os.environ.setdefault("DEEPEVAL_TELEMETRY_OPT_OUT", "YES")
from deepeval import evaluate  # noqa: E402
from deepeval.evaluate import AsyncConfig, DisplayConfig  # noqa: E402
from deepeval.metrics import ExactMatchMetric  # noqa: E402
from deepeval.test_case import LLMTestCase  # noqa: E402

answers, folder = sys.argv[1:]
with open(answers, encoding="utf-8") as f:
    rows = json.load(f)
cases = [LLMTestCase(name=r["id"], input=r["question"], actual_output=r["answer"], expected_output=r["expected"]) for r in rows]
evaluate(cases, [ExactMatchMetric()], async_config=AsyncConfig(run_async=False),
         display_config=DisplayConfig(results_folder=folder, print_results=False, show_indicator=False))
