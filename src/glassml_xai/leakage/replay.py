"""Evaluate candidate feature availability from three versioned artifacts."""

from .artifacts import GlassMLError, is_text, publish_artifact, read_artifact, utc_instant, verify_features


RULE = "feature-availability"


def _cutoff(value, role):
    try:
        return utc_instant(value)
    except ValueError:
        raise GlassMLError("invalid_input", f"The {role} cutoff must be a valid UTC timestamp.") from None


def save_check(*, cutoff, out):
    _cutoff(cutoff, "check")
    publish_artifact(
        out, {"schema_version": 1, "rule": RULE, "prediction_cutoff": cutoff}, role="check",
    )


def _timing_by_name(features):
    if not isinstance(features, list):
        raise GlassMLError("invalid_input", "The timing features field must be a list.")
    if len(features) > 256:
        raise GlassMLError("limit_exceeded", "Timing evidence exceeds the entry limit.")
    by_name = {}
    for entry in features:
        if (
            not isinstance(entry, dict)
            or entry.keys() - {"name", "available_at", "source"}
            or not is_text(entry.get("name"))
        ):
            raise GlassMLError("invalid_input", "A timing entry has an invalid identity or unknown fields.")
        by_name.setdefault(entry["name"], []).append(entry)
    return by_name


def _evaluate_feature(entries, cutoff):
    if not entries:
        return "missing_entry", None
    if len(entries) > 1:
        return "duplicate_entries", None

    entry = entries[0]
    try:
        available = utc_instant(entry.get("available_at"))
    except ValueError:
        return "invalid_availability", None
    if "source" not in entry:
        return "missing_source", None
    source = entry["source"]
    if not isinstance(source, str):
        return "invalid_source", None
    if not is_text(source):
        return "missing_source", None
    if available > cutoff:
        return None, {"name": entry["name"], "available_at": entry["available_at"], "source": source}
    return None, None


def replay_check(*, check, candidate, timing):
    """Replay a saved check and return a versioned decision report."""
    rule, check_hash = read_artifact(check, "check", {"rule", "prediction_cutoff"})
    model, candidate_hash = read_artifact(candidate, "candidate", {"model_version", "required_features"})
    evidence, timing_hash = read_artifact(timing, "timing", {"model_version", "prediction_cutoff", "features"})

    if rule["rule"] != RULE:
        raise GlassMLError("invalid_input", "The saved check uses an unsupported rule.")
    cutoff = _cutoff(rule["prediction_cutoff"], "check")
    evidence_cutoff = _cutoff(evidence["prediction_cutoff"], "timing")
    if not is_text(model["model_version"]) or not is_text(evidence["model_version"]):
        raise GlassMLError("invalid_input", "Candidate and timing require model version references.")
    if model["model_version"] != evidence["model_version"] or cutoff != evidence_cutoff:
        raise GlassMLError("incompatible_inputs", "Timing does not match the candidate version and saved cutoff.")
    names = model["required_features"]
    verify_features(names)
    by_name = _timing_by_name(evidence["features"])

    violations = []
    gaps = []
    for name in names:
        gap, violation = _evaluate_feature(by_name.get(name, ()), cutoff)
        if gap is not None:
            gaps.append({"name": name, "reason": gap})
        if violation is not None:
            violations.append(violation)

    verdict = "pass"
    if violations:
        verdict = "confirmed_leakage"
    elif gaps:
        verdict = "inconclusive"
    return {
        "schema_version": 1, "model_version": model["model_version"],
        "prediction_cutoff": rule["prediction_cutoff"], "verdict": verdict,
        "violations": violations, "gaps": gaps,
        "input_sha256": {"check": check_hash, "candidate": candidate_hash, "timing": timing_hash},
    }
