#!/usr/bin/env python3
"""Unit tests for LAB5, LAB6, and LAB7 simulation scripts (Gate 2 TDD)."""

import contextlib
import importlib.util
import inspect
import io
import random
import subprocess
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
LAB5_SCRIPT = REPO_ROOT / "LAB5" / "scripts" / "simulate_dynamic_batching.py"
LAB6_SCRIPT = REPO_ROOT / "LAB6" / "scripts" / "simulate_execution_governor.py"
LAB7_SCRIPT = REPO_ROOT / "LAB7" / "scripts" / "simulate_ks_drift.py"


def load_module_from_path(module_name: str, file_path: Path):
    """Load a Python module from an explicit file path."""
    if not file_path.is_file():
        raise FileNotFoundError(f"Expected script not found: {file_path}")
    spec = importlib.util.spec_from_file_location(module_name, str(file_path))
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot create module spec for {file_path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class TestLab7KsDrift(unittest.TestCase):
    """Tests for LAB7/scripts/simulate_ks_drift.py."""

    def _load(self):
        self.assertTrue(
            LAB7_SCRIPT.is_file(),
            f"Missing script: {LAB7_SCRIPT}",
        )
        return load_module_from_path("simulate_ks_drift", LAB7_SCRIPT)

    def test_ks_two_sample_validates_non_empty_inputs(self):
        mod = self._load()
        self.assertTrue(
            hasattr(mod, "ks_two_sample"),
            "simulate_ks_drift.py must define ks_two_sample(sample_a, sample_b)",
        )
        with self.assertRaises(ValueError):
            mod.ks_two_sample([], [1.0, 2.0, 3.0])
        with self.assertRaises(ValueError):
            mod.ks_two_sample([1.0, 2.0, 3.0], [])
        with self.assertRaises(ValueError):
            mod.ks_two_sample([], [])

    def test_ks_two_sample_stable_vs_shifted_clinical_queries(self):
        mod = self._load()
        rng = random.Random(42)
        baseline = [rng.gauss(120.0, 15.0) for _ in range(120)]
        stable = [rng.gauss(120.0, 15.0) for _ in range(120)]
        shifted = [rng.gauss(220.0, 15.0) for _ in range(120)]

        stable_res = mod.ks_two_sample(baseline, stable)
        self.assertIsInstance(stable_res, dict)
        for key in ("d_stat", "p_value", "drifted"):
            self.assertIn(key, stable_res)
        self.assertIsInstance(stable_res["drifted"], bool)
        self.assertFalse(stable_res["drifted"])
        self.assertGreaterEqual(stable_res["p_value"], 0.05)

        shifted_res = mod.ks_two_sample(baseline, shifted)
        self.assertIsInstance(shifted_res, dict)
        for key in ("d_stat", "p_value", "drifted"):
            self.assertIn(key, shifted_res)
        self.assertIsInstance(shifted_res["drifted"], bool)
        self.assertTrue(shifted_res["drifted"])
        self.assertLess(shifted_res["p_value"], 0.05)
        self.assertGreater(shifted_res["d_stat"], 0.15)

    def test_cli_exits_zero(self):
        self.assertTrue(
            LAB7_SCRIPT.is_file(),
            f"Missing script: {LAB7_SCRIPT}",
        )
        proc = subprocess.run(
            [sys.executable, str(LAB7_SCRIPT)],
            cwd=str(REPO_ROOT),
            capture_output=True,
            text=True,
            timeout=15,
        )
        self.assertEqual(
            proc.returncode,
            0,
            f"Expected exit code 0, got {proc.returncode}. stderr={proc.stderr}",
        )


class TestLab6ExecutionGovernor(unittest.TestCase):
    """Tests for LAB6/scripts/simulate_execution_governor.py."""

    def _load(self):
        self.assertTrue(
            LAB6_SCRIPT.is_file(),
            f"Missing script: {LAB6_SCRIPT}",
        )
        return load_module_from_path("simulate_execution_governor", LAB6_SCRIPT)

    def test_governor_state_has_failed(self):
        mod = self._load()
        self.assertTrue(
            hasattr(mod.GovernorState, "FAILED"),
            "GovernorState must define FAILED state",
        )

    def test_max_retries_and_retry_exhaustion_transitions_to_failed(self):
        mod = self._load()
        self.assertTrue(
            hasattr(mod.GovernorState, "FAILED"),
            "GovernorState must define FAILED state",
        )

        init_params = inspect.signature(mod.ExecutionGovernor.__init__).parameters
        self.assertIn(
            "max_retries",
            init_params,
            "ExecutionGovernor.__init__ must accept max_retries",
        )

        gov = mod.ExecutionGovernor(
            max_loops=5,
            max_token_budget=8000,
            max_retries=3,
        )
        self.assertGreaterEqual(gov.max_retries, 2)
        gov.start_session("Test retry exhaustion")

        retry_method = getattr(gov, "execute_with_retry", None) or getattr(
            gov, "retry_with_backoff", None
        )
        self.assertIsNotNone(
            retry_method,
            "ExecutionGovernor must implement execute_with_retry or retry_with_backoff",
        )

        def always_fail():
            raise RuntimeError("Upstream clinical DB unavailable (HTTP 503)")

        stdout_buf = io.StringIO()
        with contextlib.redirect_stdout(stdout_buf):
            result = retry_method(always_fail)

        self.assertEqual(gov.state, mod.GovernorState.FAILED)

        # Extract backoff delays from dict, tuple, or list return value
        delays = None
        if isinstance(result, dict):
            delays = result.get("delays") or result.get("backoff_delays")
        elif isinstance(result, (list, tuple)):
            if len(result) > 0 and isinstance(result[0], (int, float)):
                delays = list(result)
            else:
                for item in result:
                    if isinstance(item, (list, tuple)) and item and isinstance(item[0], (int, float)):
                        delays = list(item)
                        break

        self.assertIsNotNone(
            delays,
            f"Retry method must return backoff delays; got {result!r}",
        )
        self.assertGreaterEqual(len(delays), 2)
        self.assertTrue(all(d > 0 for d in delays))
        self.assertEqual(delays, sorted(delays))

        combined_output = "\n".join(gov.audit_log) + "\n" + stdout_buf.getvalue()
        self.assertTrue(
            len(combined_output.strip()) > 0
            and (
                "FAILED" in combined_output
                or "thông báo" in combined_output.lower()
                or "notify" in combined_output.lower()
                or "bác sĩ" in combined_output.lower()
                or "user" in combined_output.lower()
            ),
            f"Expected user-facing notification on FAILED transition; got: {combined_output}",
        )


class TestLab5DynamicBatching(unittest.TestCase):
    """Tests for LAB5/scripts/simulate_dynamic_batching.py."""

    def _load(self):
        self.assertTrue(
            LAB5_SCRIPT.is_file(),
            f"Missing script: {LAB5_SCRIPT}",
        )
        return load_module_from_path("simulate_dynamic_batching", LAB5_SCRIPT)

    def test_gpu_execution_time_reference_points(self):
        mod = self._load()
        self.assertAlmostEqual(mod.get_gpu_execution_time(1), 0.40, places=6)
        self.assertAlmostEqual(mod.get_gpu_execution_time(4), 0.60, places=6)
        self.assertAlmostEqual(mod.get_gpu_execution_time(8), 0.90, places=6)

    def test_deterministic_seeding_supported(self):
        mod = self._load()
        sig = inspect.signature(mod.run_simulation)
        self.assertIn(
            "seed",
            sig.parameters,
            "run_simulation must accept a 'seed' parameter for deterministic runs",
        )

        proc = subprocess.run(
            [sys.executable, str(LAB5_SCRIPT), "--help"],
            cwd=str(REPO_ROOT),
            capture_output=True,
            text=True,
            timeout=10,
        )
        self.assertEqual(proc.returncode, 0, f"--help failed: {proc.stderr}")
        self.assertIn("--seed", proc.stdout)


if __name__ == "__main__":
    unittest.main()
