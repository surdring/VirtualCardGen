"""Card number, expiry date and CVV generation for virtual Singapore cards.

The generated numbers are structurally valid (e.g. Luhn compliant) but use
fictional BIN-like prefixes that are **not** tied to real bank accounts.
"""

from __future__ import annotations

import random
from datetime import date

# Fictional prefixes that resemble UOB/SG-issued card schemes but are not
# taken from any real BIN production list. They are chosen purely for
# demonstration so that generated numbers "look" like local cards without
# mapping to real accounts.
_FAKE_BIN_PREFIXES = [
    "552999",  # fictional MasterCard-like UOB-style prefix
    "435799",  # fictional Visa-like prefix used by SG banks
]


def set_random_seed(seed: int | None) -> None:
    """Set the random seed for deterministic output in tests/debugging.

    If ``seed`` is ``None``, reseed from system randomness.
    """

    if seed is None:
        random.seed()
    else:
        random.seed(seed)


def _luhn_check_digit(number_without_check: str) -> int:
    """Compute Luhn check digit for a numeric string (no check digit yet)."""

    digits = [int(d) for d in number_without_check]
    # Starting from the right, double every second digit
    total = 0
    parity = (len(digits) + 1) % 2
    for idx, d in enumerate(digits):
        if idx % 2 == parity:
            d *= 2
            if d > 9:
                d -= 9
        total += d
    return (10 - (total % 10)) % 10


def generate_card_number() -> str:
    """Generate a 16-digit, Luhn-valid fictional card number.

    The number structure mimics typical card formats but does not use
    production BINs.
    """

    prefix = random.choice(_FAKE_BIN_PREFIXES)
    body_length = 16 - len(prefix) - 1
    body = "".join(str(random.randint(0, 9)) for _ in range(body_length))
    without_check = prefix + body
    check_digit = _luhn_check_digit(without_check)
    return without_check + str(check_digit)


def generate_expiry(min_years_ahead: int = 3, max_years_ahead: int = 5) -> str:
    """Generate an expiry date in MM/YY format 3–5 years in the future."""

    if min_years_ahead < 1:
        min_years_ahead = 1
    if max_years_ahead < min_years_ahead:
        max_years_ahead = min_years_ahead

    today = date.today()
    year = today.year + random.randint(min_years_ahead, max_years_ahead)
    month = random.randint(1, 12)
    return f"{month:02d}/{year % 100:02d}"


def generate_cvv() -> str:
    """Generate a 3-digit CVV string."""

    return f"{random.randint(0, 999):03d}"
