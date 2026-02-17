import os

os.environ["SQLGLOTRS_TOKENIZER"] = "0"

import sys
import pyperf

import sqlglot

# Add the project root to the path so we can import from tests
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tests.helpers import load_sql_fixture_pairs

# Deeply nested conditions currently require a lot of recursion
sys.setrecursionlimit(10000)


def get_tpch_setup():
    return [sql for _, sql, _ in load_sql_fixture_pairs("optimizer/tpc-h/tpc-h.sql")] * 500


def python_parse(expressions):
    for e in expressions:
        sqlglot.parse_one(e, error_level=sqlglot.ErrorLevel.IGNORE)


def run_benchmarks():
    runner = pyperf.Runner()

    benchmarks = {
        "tpch": get_tpch_setup,
    }

    for benchmark_name, benchmark_setup in benchmarks.items():
        expressions = benchmark_setup()

        runner.bench_func(f"python_parse_{benchmark_name}", python_parse, expressions)


if __name__ == "__main__":
    run_benchmarks()
