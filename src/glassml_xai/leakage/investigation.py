"""Inspect one probability from a trusted, fitted decision tree."""

import math
import platform
import sys
from time import perf_counter

from .artifacts import GlassMLError, MAX_INPUT_BYTES, is_text, publish_artifact, verify_features


TOLERANCE = 1e-6


def _fitted_schema(model):
    try:
        from sklearn.tree import DecisionTreeClassifier
    except ImportError:
        raise GlassMLError("execution_failed", "Install the investigation extra to use a fitted model.") from None
    if (
        type(model) is not DecisionTreeClassifier
        or getattr(model, "n_outputs_", None) != 1
        or getattr(model, "n_classes_", None) != 2
        or not hasattr(model, "tree_")
    ):
        raise GlassMLError("invalid_input", "Use a fitted single-output binary DecisionTreeClassifier.")
    schema = getattr(model, "feature_names_in_", None)
    names = schema.tolist() if schema is not None else []
    verify_features(names)
    return names


def export_candidate(model, *, model_version, out):
    """Publish the fitted feature schema bound to a caller-supplied model version."""
    if not is_text(model_version):
        raise GlassMLError("invalid_input", "A model version reference is required.")
    names = _fitted_schema(model)
    publish_artifact(
        out, {"schema_version": 1, "model_version": model_version, "required_features": names},
        role="candidate", max_bytes=MAX_INPUT_BYTES,
    )
    return model_version


def _class_label(value, numpy):
    if isinstance(value, numpy.generic):
        value = value.item()
    if type(value) in (str, bool, int) or (type(value) is float and math.isfinite(value)):
        return value
    raise GlassMLError("invalid_input", "Select a supported fitted class label.")


def _named_data(frame, names, role, maximum_rows, pandas, numpy):
    if not isinstance(frame, pandas.DataFrame) or len(frame) == 0:
        raise GlassMLError("invalid_input", f"The {role} requires a nonempty named data frame.")
    if len(frame) > maximum_rows:
        raise GlassMLError("limit_exceeded", f"The {role} exceeds its row limit.")
    if not frame.columns.is_unique or set(frame.columns) != set(names):
        raise GlassMLError("invalid_input", f"The {role} columns must match the fitted features.")
    for dtype in frame.dtypes:
        if not pandas.api.types.is_numeric_dtype(dtype) or pandas.api.types.is_complex_dtype(dtype):
            raise GlassMLError("invalid_input", f"The {role} requires finite numeric values.")
    ordered = frame.loc[:, names]
    try:
        with numpy.errstate(over="ignore", invalid="ignore"):
            aligned = ordered.astype(numpy.float32)
        finite = bool(numpy.isfinite(aligned.to_numpy()).all())
    except (ValueError, TypeError, OverflowError):
        finite = False
    if not finite:
        raise GlassMLError("invalid_input", f"The {role} requires finite model-compatible values.")
    return aligned


def explain_prediction(
    model, row, *, background, selected_class, model_version,
    evaluation_reference, row_reference, background_reference,
):
    """Explain one selected fitted class probability against an explicit background."""
    started = perf_counter()
    references = {
        "model_version": model_version, "evaluation_reference": evaluation_reference,
        "row_reference": row_reference, "background_reference": background_reference,
    }
    if not all(is_text(value) for value in references.values()):
        raise GlassMLError("invalid_input", "Supply all immutable explanation references.")
    names = _fitted_schema(model)
    if model.tree_.node_count > 1023 or model.tree_.max_depth > 16:
        raise GlassMLError("limit_exceeded", "The fitted tree exceeds the investigation limits.")
    try:
        import numpy
        import pandas
        import shap
        import sklearn
    except ImportError:
        raise GlassMLError("execution_failed", "The investigation dependencies could not be imported.") from None

    label = _class_label(selected_class, numpy)
    classes = [_class_label(value, numpy) for value in model.classes_]
    indices = [index for index, value in enumerate(classes) if type(label) is type(value) and value == label]
    if len(indices) != 1:
        raise GlassMLError("invalid_input", "The selected class must exactly match one fitted class.")
    index = indices[0]
    aligned_row = _named_data(row, names, "evaluation row", 1, pandas, numpy)
    aligned_background = _named_data(background, names, "background", 100, pandas, numpy)
    try:
        probability = float(model.predict_proba(aligned_row)[0, index])
        explainer = shap.TreeExplainer(
            model, data=aligned_background, model_output="probability", feature_perturbation="interventional",
        )
        explanation = explainer(aligned_row, check_additivity=False)
        if explanation.values.shape != (1, len(names), 2) or explanation.base_values.shape != (1, 2):
            raise GlassMLError("execution_failed", "The explanation returned an unsupported output shape.")
        contributions = [float(value) for value in explanation.values[0, :, index]]
        baseline = float(explanation.base_values[0, index])
        error = abs(probability - (baseline + math.fsum(contributions)))
    except GlassMLError:
        raise
    except Exception:
        raise GlassMLError("execution_failed", "The selected probability could not be explained.") from None
    if not math.isfinite(error) or error > TOLERANCE:
        raise GlassMLError("execution_failed", "The explanation did not reconstruct the selected probability.")
    return {
        **references,
        "selected_class": label, "output_space": "probability",
        "selected_probability": probability, "baseline": baseline, "reconstruction_error": error,
        "attributions": [
            {"name": name, "contribution": contribution}
            for name, contribution in zip(names, contributions, strict=True)
        ],
        "method": "Tree SHAP", "feature_perturbation": "interventional",
        "background_rows": len(aligned_background), "tolerance": TOLERANCE,
        "environment": {
            "python": platform.python_version(), "os": sys.platform, "architecture": platform.machine(),
            "device": "cpu", "numpy": numpy.__version__, "pandas": pandas.__version__,
            "scikit_learn": sklearn.__version__, "shap": shap.__version__,
        },
        "elapsed_seconds": perf_counter() - started,
        "limitations": "One selected row and class probability under the supplied background. "
                       "Reconstruction checks numerical consistency. Timing evidence determines leakage.",
    }
