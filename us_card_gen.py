from __future__ import annotations

import argparse
import json
import random
from dataclasses import dataclass
from datetime import date
from typing import Any

from src.virtual_card.us_data import FIRST_NAMES, LAST_NAMES, STREETS, US_CITIES

@dataclass
class USAddress:
    name: str
    address1: str
    city: str
    state: str
    zip: str


def generate_card_number_from_mask(mask: str) -> str:
    """Generate a card number from a BIN mask using Luhn, like the userscript.

    Mask example: "559888035xxxxxxx" (x will be replaced with random digits).
    The last digit will be replaced by the Luhn check digit.
    """

    # Fill x/X positions with random digits
    card_number = "".join(
        str(random.randint(0, 9)) if ch.lower() == "x" else ch for ch in mask
    )

    # Remove last digit before computing check digit
    card_number = card_number[:-1]

    # Luhn algorithm as in the JS script (starting from right, toggle doubling)
    total = 0
    should_double = True
    for ch in reversed(card_number):
        digit = int(ch)
        if should_double:
            digit *= 2
            if digit > 9:
                digit -= 9
        total += digit
        should_double = not should_double

    check_digit = (10 - (total % 10)) % 10
    return card_number + str(check_digit)


def generate_expiry_and_cvv() -> tuple[str, str]:
    """Generate expiry (MM/YY) and CVV, similar to the userscript."""

    today = date.today()
    month = random.randint(1, 12)
    year = today.year + random.randint(1, 2)
    expiry = f"{month:02d}/{year % 100:02d}"

    cvv = str(random.randint(100, 999))
    return expiry, cvv


def generate_us_address() -> USAddress:
    """Generate a US address similar to the JS userscript logic."""

    first = random.choice(FIRST_NAMES)
    last = random.choice(LAST_NAMES)
    name = f"{first} {last}"

    street_number = random.randint(1000, 9999)
    street = random.choice(STREETS)
    address1 = f"{street_number} {street}"

    city_info = random.choice(US_CITIES)

    return USAddress(
        name=name,
        address1=address1,
        city=city_info["name"],
        state=city_info["state"],
        zip=city_info["zip"],
    )


def generate_record(bin_mask: str) -> dict[str, Any]:
    card_number = generate_card_number_from_mask(bin_mask)
    expiry, cvv = generate_expiry_and_cvv()
    addr = generate_us_address()

    return {
        "card_number": card_number,
        "expiry": expiry,
        "cvv": cvv,
        "name": addr.name,
        "address1": addr.address1,
        "city": addr.city,
        "state": addr.state,
        "zip": addr.zip,
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Generate US-style card info using a BIN mask, following the logic "
            "from cursor-auto-fill.user.js."
        )
    )
    parser.add_argument(
        "--bin-mask",
        type=str,
        required=True,
        help="BIN mask, e.g. 559888035xxxxxxx (x will be random digits)",
    )
    parser.add_argument(
        "--count",
        type=int,
        default=1,
        help="Number of records to generate (default: 1)",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output JSON instead of human-readable text",
    )

    args = parser.parse_args()
    count = args.count if args.count and args.count > 0 else 1

    records = [generate_record(args.bin_mask) for _ in range(count)]

    if args.json:
        print(json.dumps(records, ensure_ascii=False, indent=2))
    else:
        lines: list[str] = []
        for idx, record in enumerate(records, start=1):
            prefix = f"Card #{idx}" if count > 1 else "Card"
            lines.append(f"{prefix}")
            lines.append("-" * 32)
            lines.append(f"Number  : {record['card_number']}")
            lines.append(f"Expiry  : {record['expiry']}")
            lines.append(f"CVV     : {record['cvv']}")
            lines.append(f"Name    : {record['name']}")
            lines.append(f"Address : {record['address1']}")
            lines.append(
                f"City/State/ZIP : {record['city']}, {record['state']} {record['zip']}"
            )
            if idx != count:
                lines.append("")
        print("\n".join(lines))


if __name__ == "__main__":  # pragma: no cover
    main()
