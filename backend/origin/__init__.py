"""ORIGIN: which conclusions still stand when a source changes?"""

from importlib.metadata import version as installed_version


def version() -> str:
    """Return the installed version of ORIGIN, as set in pyproject.toml."""
    return installed_version("origin-knowledge")
