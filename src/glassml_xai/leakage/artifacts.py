"""Read bounded JSON artifacts and publish complete files without replacement."""

from datetime import datetime
import hashlib
import json
import logging
import math
import os
from pathlib import Path
import re
import stat
import tempfile


MAX_INPUT_BYTES = 1024 * 1024
MAX_FEATURES = 128
_UTC = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(?:\.[0-9]{1,6})?Z")


class GlassMLError(Exception):
    """A controlled failure with a diagnostic safe for CLI output."""

    def __init__(self, code, message):
        super().__init__(message)
        self.code = code
        self.message = message


def utc_instant(value):
    if not isinstance(value, str) or _UTC.fullmatch(value) is None:
        raise ValueError("Expected a UTC timestamp.")
    return datetime.fromisoformat(value)


def is_text(value):
    return isinstance(value, str) and bool(value.strip())


def verify_features(names):
    if not isinstance(names, list) or not names or any(not is_text(name) for name in names):
        raise GlassMLError("invalid_input", "Candidate requires a nonempty ordered list of feature names.")
    if len(names) > MAX_FEATURES:
        raise GlassMLError("limit_exceeded", "Candidate exceeds the feature limit.")
    if len(set(names)) != len(names):
        raise GlassMLError("invalid_input", "Candidate feature names must be unique.")


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate object member.")
        result[key] = value
    return result


def _finite_float(text):
    value = float(text)
    if not math.isfinite(value):
        raise ValueError("Unexpected nonfinite number.")
    return value


def read_artifact(path, role, fields):
    try:
        source = Path(path)
        if not stat.S_ISREG(source.stat().st_mode):
            raise GlassMLError("invalid_input", f"The {role} must be a regular file.")
        flags = os.O_RDONLY | getattr(os, "O_BINARY", 0) | getattr(os, "O_NONBLOCK", 0)
        with os.fdopen(os.open(source, flags), "rb") as stream:
            if not stat.S_ISREG(os.fstat(stream.fileno()).st_mode):
                raise GlassMLError("invalid_input", f"The {role} must be a regular file.")
            payload = stream.read(MAX_INPUT_BYTES + 1)
    except (OSError, TypeError, ValueError):
        raise GlassMLError("invalid_input", f"The {role} file could not be read.") from None
    if len(payload) > MAX_INPUT_BYTES:
        raise GlassMLError("limit_exceeded", f"The {role} file exceeds 1 MiB.")
    try:
        document = json.loads(
            payload.decode("utf-8"), object_pairs_hook=_unique_object,
            parse_float=_finite_float, parse_constant=_finite_float,
        )
    except (ValueError, RecursionError):
        raise GlassMLError("invalid_input", f"The {role} must contain strict UTF-8 JSON.") from None
    if not isinstance(document, dict) or type(document.get("schema_version")) is not int:
        raise GlassMLError("invalid_input", f"The {role} requires an integer schema version.")
    if document["schema_version"] != 1:
        raise GlassMLError("unsupported_version", f"The {role} schema version is unsupported.")
    if document.keys() != fields | {"schema_version"}:
        raise GlassMLError("invalid_input", f"The {role} has missing or unknown fields.")
    return document, hashlib.sha256(payload).hexdigest()


def publish_artifact(path, document, *, role, max_bytes=None):
    temp_path = None
    try:
        destination = Path(path)
        payload = (json.dumps(document, allow_nan=False, sort_keys=True) + "\n").encode("utf-8")
        if max_bytes is not None and len(payload) > max_bytes:
            raise GlassMLError("limit_exceeded", f"The {role} would exceed 1 MiB.")
        descriptor, temp_path = tempfile.mkstemp(dir=destination.parent, suffix=".tmp")
        with os.fdopen(descriptor, "wb") as stream:
            stream.write(payload)
            stream.flush()
            os.fsync(stream.fileno())
        os.link(temp_path, destination)
    except FileExistsError:
        raise GlassMLError("publication_failed", f"The {role} destination already exists.") from None
    except (OSError, TypeError, ValueError):
        raise GlassMLError("publication_failed", f"The {role} could not be published.") from None
    finally:
        if temp_path is not None:
            try:
                os.unlink(temp_path)
            except OSError:
                logging.getLogger(__name__).warning("A temporary artifact could not be removed.")
