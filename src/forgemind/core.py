"""Small deterministic core that real sensors and models can plug into."""

from dataclasses import dataclass
from math import hypot


@dataclass(frozen=True)
class GeometryReference:
    """A minimal geometric constraint; adapters can populate this from CAD."""

    feature_id: str
    expected_x: float
    expected_y: float
    tolerance: float


@dataclass(frozen=True)
class Observation:
    """A sensor or model observation in the same reference frame as the CAD."""

    feature_id: str
    x: float
    y: float
    source: str
    timestamp_ns: int


@dataclass(frozen=True)
class AnomalyResult:
    feature_id: str
    distance: float
    threshold: float
    is_anomaly: bool


@dataclass(frozen=True)
class ReviewDecision:
    result: AnomalyResult
    evidence: tuple[str, ...]


def assess_observation(
    reference: GeometryReference, observation: Observation
) -> ReviewDecision:
    """Compare an observation with its geometric reference and preserve evidence."""

    if reference.feature_id != observation.feature_id:
        raise ValueError("reference and observation must identify the same feature")
    distance = hypot(
        observation.x - reference.expected_x,
        observation.y - reference.expected_y,
    )
    result = AnomalyResult(
        feature_id=reference.feature_id,
        distance=distance,
        threshold=reference.tolerance,
        is_anomaly=distance > reference.tolerance,
    )
    status = "outside" if result.is_anomaly else "within"
    evidence = (
        f"source={observation.source}",
        f"timestamp_ns={observation.timestamp_ns}",
        f"offset={distance:.4f}",
        f"tolerance={reference.tolerance:.4f}",
        f"status={status}",
    )
    return ReviewDecision(result=result, evidence=evidence)
