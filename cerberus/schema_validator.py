"""Standard-library JSON Schema structural validator for CERBERUS schemas."""

from __future__ import annotations

import json
import re
from datetime import date, datetime
from pathlib import Path
from typing import Any


class SchemaValidationError(ValueError):
    """Raised when a JSON instance fails validation against a schema."""

    def __init__(self, errors: list[str]) -> None:
        self.errors = errors
        super().__init__("; ".join(errors))


def load_schema(schema_path: str | Path) -> dict[str, Any]:
    """Load a JSON Schema file from disk."""
    path = Path(schema_path)
    with path.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, dict):
        raise ValueError(f"Schema at {path} must be a JSON object.")
    return data


def _matches_type(value: Any, expected: str) -> bool:
    if expected == "object":
        return isinstance(value, dict)
    if expected == "array":
        return isinstance(value, list)
    if expected == "string":
        return isinstance(value, str)
    if expected == "boolean":
        return isinstance(value, bool)
    if expected == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if expected == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if expected == "null":
        return value is None
    return True


def _validate_format(value: str, fmt: str, path: str, errors: list[str]) -> None:
    if fmt == "date":
        try:
            date.fromisoformat(value)
        except ValueError:
            errors.append(f"{path}: {value!r} is not a valid YYYY-MM-DD date.")
    elif fmt == "date-time":
        normalized = value[:-1] + "+00:00" if value.endswith("Z") else value
        try:
            datetime.fromisoformat(normalized)
        except ValueError:
            errors.append(f"{path}: {value!r} is not a valid ISO-8601 date-time.")


def validate_instance(instance: Any, schema: dict[str, Any], path: str = "$") -> list[str]:
    """Validate a Python/JSON structure against a subset of JSON Schema Draft 2020-12."""
    errors: list[str] = []

    expected_type = schema.get("type")
    if expected_type is not None:
        allowed_types = expected_type if isinstance(expected_type, list) else [expected_type]
        if not any(_matches_type(instance, item) for item in allowed_types):
            errors.append(f"{path}: expected type {expected_type!r}, got {type(instance).__name__}.")
            return errors

    if "const" in schema and instance != schema["const"]:
        errors.append(f"{path}: expected constant {schema['const']!r}, got {instance!r}.")

    if "enum" in schema and instance not in schema["enum"]:
        errors.append(f"{path}: value {instance!r} is not in allowed enum {schema['enum']!r}.")

    if isinstance(instance, str):
        min_len = schema.get("minLength")
        if min_len is not None and len(instance) < min_len:
            errors.append(f"{path}: string length {len(instance)} is less than minLength {min_len}.")
        pattern = schema.get("pattern")
        if pattern is not None and not re.search(pattern, instance):
            errors.append(f"{path}: value {instance!r} does not match pattern {pattern!r}.")
        fmt = schema.get("format")
        if fmt is not None:
            _validate_format(instance, fmt, path, errors)

    if isinstance(instance, list):
        min_items = schema.get("minItems")
        if min_items is not None and len(instance) < min_items:
            errors.append(f"{path}: array has {len(instance)} items; minimum is {min_items}.")
        item_schema = schema.get("items")
        if isinstance(item_schema, dict):
            for idx, item in enumerate(instance):
                errors.extend(validate_instance(item, item_schema, f"{path}[{idx}]"))

    if isinstance(instance, dict):
        for req_key in schema.get("required") or []:
            if req_key not in instance:
                errors.append(f"{path}: missing required key {req_key!r}.")

        properties = schema.get("properties") or {}
        additional = schema.get("additionalProperties", True)
        for key, value in instance.items():
            child_path = f"{path}.{key}"
            if key in properties:
                errors.extend(validate_instance(value, properties[key], child_path))
            elif additional is False:
                errors.append(f"{path}: unexpected property {key!r}.")
            elif isinstance(additional, dict):
                errors.extend(validate_instance(value, additional, child_path))

    return errors
