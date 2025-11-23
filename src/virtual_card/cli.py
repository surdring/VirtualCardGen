"""Command-line interface for generating virtual Singapore cards."""

from __future__ import annotations

import argparse
import json
import os
import random
from datetime import datetime
from typing import Any, Optional

try:
    from faker import Faker  # type: ignore
except Exception:  # pragma: no cover - optional dependency
    Faker = None  # type: ignore

from us_card_gen import (  # type: ignore
    generate_card_number_from_mask,
    generate_expiry_and_cvv,
    generate_us_address,
)

from . import (
    generate_card_number,
    generate_cvv,
    generate_expiry,
    generate_singapore_orchard_address,
    set_random_seed,
)


def _init_random_seed_from_env() -> None:
    """Optionally set random seed from environment for reproducibility."""

    seed_val: Optional[int]
    raw = os.getenv("VIRTUAL_CARD_SEED")
    if raw is None:
        seed_val = None
    else:
        try:
            seed_val = int(raw)
        except ValueError:
            seed_val = None
    set_random_seed(seed_val)


def _generate_cardholder_name() -> str:
    """Generate a plausible English cardholder name.

    Uses Faker if available, otherwise falls back to a small name list.
    """

    if Faker is not None:
        faker = Faker("en_SG")
        return faker.name()

    first_names = [
        "Alex",
        "Jamie",
        "Taylor",
        "Jordan",
        "Morgan",
        "Casey",
    ]
    last_names = [
        "Tan",
        "Lim",
        "Lee",
        "Ng",
        "Chong",
        "Goh",
    ]
    return f"{random.choice(first_names)} {random.choice(last_names)}"


def _generate_single_card() -> dict[str, Any]:
    """Generate a single virtual card record as a dictionary."""

    card_number = generate_card_number()
    expiry = generate_expiry()
    cvv = generate_cvv()
    address = generate_singapore_orchard_address()
    holder_name = _generate_cardholder_name()

    return {
        "cardholder_name": holder_name,
        "card_number": card_number,
        "expiry": expiry,
        "cvv": cvv,
        "country": address.country,
        "city": address.city,
        "address": address.street_line,
        "postal_code": address.postal_code,
        "note": "This is a fictional card for testing/demo only.",
    }


def _generate_single_us_card(bin_mask: str) -> dict[str, Any]:
    """Generate a single US-style virtual card record using a BIN mask.

    This follows the same logic as the cursor-auto-fill.user.js script:
    - Use a BIN mask with "x" placeholders and compute a Luhn check digit
    - Generate an expiry date 1–2 years in the future
    - Generate a 3-digit CVV
    - Generate a US name and address
    """

    card_number = generate_card_number_from_mask(bin_mask)
    expiry, cvv = generate_expiry_and_cvv()
    addr = generate_us_address()

    return {
        "cardholder_name": addr.name,
        "card_number": card_number,
        "expiry": expiry,
        "cvv": cvv,
        "country": "United States",
        "city": addr.city,
        "address": addr.address1,
        "postal_code": addr.zip,
        "note": "This is a fictional card for testing/demo only.",
    }


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Generate fictional Singapore virtual card data.",
    )
    parser.add_argument(
        "--mode",
        choices=["sg", "us"],
        default="sg",
        help=(
            "Generation mode: 'sg' for Singapore cards (default), "
            "'us' for US-style cards using a BIN mask."
        ),
    )
    parser.add_argument(
        "--count",
        type=int,
        default=10,
        help="Number of cards to generate (default: 10).",
    )
    parser.add_argument(
        "--bin-mask",
        type=str,
        default="559888035xxxxxxx",
        help=(
            "BIN mask for US mode, e.g. 559888035xxxxxxx (x will be random digits); "
            "ignored in Singapore mode."
        ),
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output data as JSON instead of human-readable text.",
    )
    parser.add_argument(
        "--output",
        type=str,
        help="Optional file path to write the generated data.",
    )
    return parser


def main(argv: Optional[list[str]] = None) -> int:
    """Entry point for the virtual card CLI.

    By default, generates 10 fictional Singapore virtual cards and prints
    them in a human-readable format. Use --count to control how many cards
    to generate, --json for JSON output, and --output to write results to
    a file.
    """

    _init_random_seed_from_env()

    parser = _build_parser()
    args = parser.parse_args(argv)
    count = args.count if args.count and args.count > 0 else 1

    if args.mode == "sg":
        cards = [_generate_single_card() for _ in range(count)]
    else:
        cards = [_generate_single_us_card(args.bin_mask) for _ in range(count)]

    if args.json:
        rendered = json.dumps(cards, ensure_ascii=False, indent=2)
    else:
        lines: list[str] = []
        for idx, card in enumerate(cards, start=1):
            if count > 1:
                lines.append(f"Virtual Card #{idx} (Singapore DEMO ONLY)")
            else:
                lines.append("Virtual Card (Singapore DEMO ONLY)")
            lines.append("-" * 40)
            lines.append(f"Cardholder Name : {card['cardholder_name']}")
            lines.append(f"Card Number     : {card['card_number']}")
            lines.append(f"Expiry          : {card['expiry']}")
            lines.append(f"CVV             : {card['cvv']}")
            lines.append(f"Country         : {card['country']}")
            lines.append(f"City            : {card['city']}")
            lines.append(f"Address         : {card['address']}")
            lines.append(f"Postal Code     : {card['postal_code']}")
            lines.append(f"Note            : {card['note']}")
            if idx != count:
                lines.append("")
        rendered = "\n".join(lines)

    print(rendered)

    if args.output:
        output_path = args.output
        # If output is a directory, auto-generate a filename based on
        # current timestamp down to the second.
        if os.path.isdir(output_path):
            suffix = "json" if args.json else "txt"
            ts = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"virtual_cards_{ts}.{suffix}"
            output_path = os.path.join(output_path, filename)

        with open(output_path, "w", encoding="utf-8") as fp:
            fp.write(rendered)

    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
