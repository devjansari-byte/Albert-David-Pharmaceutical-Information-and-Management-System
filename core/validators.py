"""Shared form validation helpers used across AlbertDavidPIMS apps."""

import re

from django.core.exceptions import ValidationError


def normalize_phone_and_validate(value: str, min_digits: int = 7) -> str:
    """Ensure phone numbers contain enough digits and return stripped text."""
    cleaned = (value or "").strip()
    digits = re.sub(r"\D", "", cleaned)
    if len(digits) < min_digits:
        raise ValidationError(f"Enter a valid phone number with at least {min_digits} digits.")
    return cleaned


def validate_trimmed_min_length(value: str, min_length: int, field_label: str) -> str:
    """Ensure a string meets a minimum non-whitespace character count."""
    cleaned = (value or "").strip()
    if len(cleaned) < min_length:
        raise ValidationError(f"{field_label} must be at least {min_length} characters long.")
    return cleaned
