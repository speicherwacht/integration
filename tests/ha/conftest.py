"""Fixtures for Home Assistant tests.

The harness is Home Assistant's pytest-homeassistant; the job "compat" (Home
Assistant 2026.4, older than that package) runs the discontinued
pytest-homeassistant-custom-component instead, made importable under the new
name below. Both need Linux (fcntl). Without either (local Windows
development) these tests are not collected; CI runs them.
"""

from __future__ import annotations

import importlib
import importlib.util
import sys
from typing import Any

import pytest

CHARGED = "sensor.battery_charged"
DISCHARGED = "sensor.battery_discharged"
SOC = "sensor.battery_soc"

ENERGY = {
    "unit_of_measurement": "kWh",
    "device_class": "energy",
    "state_class": "total_increasing",
}
PERCENT = {
    "unit_of_measurement": "%",
    "device_class": "battery",
    "state_class": "measurement",
}


def set_sources(hass: Any, **changes: dict[str, Any]) -> None:
    """Source entities with usable units and state classes."""
    hass.states.async_set(CHARGED, "1000.0", changes.get("charged", ENERGY))
    hass.states.async_set(DISCHARGED, "900.0", changes.get("discharged", ENERGY))
    hass.states.async_set(SOC, "50.0", changes.get("soc", PERCENT))


# The harness modules the tests import; same names in both packages.
HARNESS_MODULES = (
    "",
    ".common",
    ".test_util",
    ".test_util.aiohttp",
    ".components",
    ".components.recorder",
    ".components.recorder.common",
)
if (
    importlib.util.find_spec("pytest_homeassistant") is None
    and importlib.util.find_spec("pytest_homeassistant_custom_component") is not None
):
    for _suffix in HARNESS_MODULES:
        try:
            _module = importlib.import_module(
                "pytest_homeassistant_custom_component" + _suffix
            )
        except ImportError:
            continue  # not in this version; a test importing it fails visibly
        sys.modules["pytest_homeassistant" + _suffix] = _module

if "pytest_homeassistant" not in sys.modules and (
    importlib.util.find_spec("pytest_homeassistant") is None
):
    collect_ignore_glob = ["test_*.py"]
else:

    @pytest.fixture(autouse=True)
    def auto_enable_custom_integrations(enable_custom_integrations: None) -> None:
        """Allow loading custom_components/speicherwacht in every test."""
