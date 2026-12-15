# Copyright (c) 2026 Adrien40
# SPDX-License-Identifier: GPL-3.0-only

"""Keeps the Home Assistant version the integration declares in line with the
versions it is tested on, so the declared minimum can never be a version the
tests (and therefore the integration) have not been run against."""

import json
import os
import re
from pathlib import Path

import pytest
import yaml
from awesomeversion import AwesomeVersion
from homeassistant.const import __version__ as installed_version

ROOT = Path(__file__).parent.parent


@pytest.fixture(scope="module")
def declared_minimum() -> str:
    return json.loads((ROOT / "hacs.json").read_text())["homeassistant"]


def test_tests_run_on_at_least_the_declared_minimum(declared_minimum):
    assert AwesomeVersion(installed_version) >= AwesomeVersion(declared_minimum)


def test_min_ha_job_runs_on_the_declared_minimum_release_series(declared_minimum):
    """When running the oldest-supported-HA job (HYDRAO_EXPECT_MIN_HA=1),
    the installed Home Assistant must match the exact series declared in
    hacs.json, not something newer."""
    if os.environ.get("HYDRAO_EXPECT_MIN_HA") != "1":
        pytest.skip("Only enforced when HYDRAO_EXPECT_MIN_HA=1")

    installed = AwesomeVersion(installed_version)
    minimum = AwesomeVersion(declared_minimum)

    assert (installed.major, installed.minor) == (minimum.major, minimum.minor)


def test_the_min_test_requirements_pin_the_declared_minimum(declared_minimum):
    """requirements_test_min.txt documents which Home Assistant it targets in
    its comments; the plugin it pins must be the one built for that release."""
    text = (ROOT / "requirements_test_min.txt").read_text()

    assert re.search(r"^pytest-homeassistant-custom-component==\S+", text, re.MULTILINE)
    assert f"Home Assistant {declared_minimum.rsplit('.', 1)[0]}" in text


def test_tests_workflow_runs_on_both_latest_and_oldest_home_assistant():
    """The Tests workflow gates 100% coverage on requirements_test.txt and
    also runs the suite on requirements_test_min.txt."""
    workflow = yaml.safe_load(
        (ROOT / ".github" / "workflows" / "tests.yaml").read_text(encoding="utf-8")
    )
    commands = {
        name: "\n".join(step.get("run", "") for step in job["steps"])
        for name, job in workflow["jobs"].items()
    }

    min_jobs = [c for c in commands.values() if "requirements_test_min.txt" in c]
    gate_jobs = [c for c in commands.values() if "--cov-fail-under=100" in c]
    assert len(min_jobs) == 1 and "pytest" in min_jobs[0]
    assert len(gate_jobs) == 1
    assert "requirements_test_min.txt" not in gate_jobs[0]
