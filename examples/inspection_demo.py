from forgemind import GeometryReference, Observation, assess_observation


def main() -> None:
    reference = GeometryReference(
        feature_id="mounting-hole-07",
        expected_x=100.0,
        expected_y=40.0,
        tolerance=0.75,
    )
    observation = Observation(
        feature_id="mounting-hole-07",
        x=100.62,
        y=40.41,
        source="simulated-camera",
        timestamp_ns=1_720_000_000,
    )
    decision = assess_observation(reference, observation)
    print(f"anomaly={decision.result.is_anomaly}")
    print("evidence:")
    for item in decision.evidence:
        print(f"  - {item}")


if __name__ == "__main__":
    main()
