import pytest

from forgemind import GeometryReference, Observation, assess_observation


def test_observation_within_tolerance_is_accepted():
    decision = assess_observation(
        GeometryReference("f1", 0.0, 0.0, 1.0),
        Observation("f1", 0.6, 0.8, "test-sensor", 1),
    )

    assert decision.result.distance == pytest.approx(1.0)
    assert decision.result.is_anomaly is False
    assert "status=within" in decision.evidence


def test_observation_outside_tolerance_is_flagged():
    decision = assess_observation(
        GeometryReference("f1", 0.0, 0.0, 1.0),
        Observation("f1", 1.1, 0.0, "test-sensor", 1),
    )

    assert decision.result.is_anomaly is True
    assert "status=outside" in decision.evidence


def test_mismatched_features_fail_loudly():
    with pytest.raises(ValueError, match="same feature"):
        assess_observation(
            GeometryReference("f1", 0.0, 0.0, 1.0),
            Observation("f2", 0.0, 0.0, "test-sensor", 1),
        )
