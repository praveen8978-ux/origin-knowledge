import pytest
from check_packs import check


def make_pack(doc="S1", expected=None):
    return {
        "documents": [{"id": "S1", "text": "Lunch is late."}],
        "claims": [{"id": "S1.1", "doc": "S1", "text": "Lunch is late."}],
        "support_groups": [],
        "events": [{"id": "retract-S1", "doc": doc, "expected": expected or {}}],
    }


def test_good_event_has_no_errors():
    assert check(make_pack(expected={"S1.1": "unsupported"})) == []


@pytest.mark.parametrize(
    ("pack", "message"),
    [
        (make_pack(expected={"S1.1": "unsupported", "S9.9": "weakened"}), "unknown ID S9.9"),
        (make_pack(expected={"S1.1": "unchanged"}), "S1.1 has invalid status 'unchanged'"),
        (make_pack(expected={}), "no expected status for S1.1"),
        (make_pack(doc="S9", expected={"S1.1": "unsupported"}), "unknown document S9"),
    ],
)
def test_bad_event_is_reported(pack, message):
    assert check(pack) == [f"retract-S1: {message}"]
