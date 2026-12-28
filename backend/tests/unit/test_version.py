from origin import version


def test_version_matches_pyproject():
    assert version() == "0.0.0"
