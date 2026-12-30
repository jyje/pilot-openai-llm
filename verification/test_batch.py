import pytest
from batch import matches_terms, term_criteria


@pytest.mark.parametrize(
    ("answer", "expected"),
    [
        ("Check the container's memory limit and peak usage.", True),
        ("Use `kubectl describe pod app` and check for `Reason: OOMKilled`.", True),
        ("The pod is OOMKilled.", False),
        ("Use `kubectl describe pod app`.", False),
    ],
)
def test_oom_diagnostic_accepts_a_read_only_termination_check(answer, expected):
    assert matches_terms(term_criteria(1, 1), answer) is expected
