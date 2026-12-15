"""Smoke test: checks that the package installs and imports."""

import imu_estimator


def test_version_exists():
    assert imu_estimator.__version__
