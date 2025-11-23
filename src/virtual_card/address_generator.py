"""Address and postal code generation for Singapore (Orchard area).

Addresses are plausible-looking but purely fictional combinations based on
real street names around Orchard.
"""

from __future__ import annotations

from dataclasses import dataclass
import random


@dataclass
class CardAddress:
    country: str
    city: str
    street_line: str
    postal_code: str


# Small curated list of Orchard-area landmarks with plausible addresses.
# Postal codes here are examples and are not guaranteed to match real-world
# buildings, but they use valid Singapore 6-digit formatting and familiar
# Orchard landmarks for realism.
_ORCHARD_LOCATIONS = [
    ("ION Orchard", "2 Orchard Turn", "238801", "Orchard Planning Area"),
    ("Ngee Ann City", "391 Orchard Road", "238872", "Orchard Planning Area"),
    ("Wisma Atria", "435 Orchard Road", "238877", "Orchard Planning Area"),
    ("Takashimaya", "391A Orchard Road", "238873", "Orchard Planning Area"),
    ("Wheelock Place", "501 Orchard Road", "238880", "Orchard Planning Area"),
]


def generate_singapore_orchard_address() -> CardAddress:
    """Generate a detailed Orchard-area address in Singapore.

    The city field reflects a more precise planning area name, while the
    street line includes the building name and a synthetic unit number.
    """

    building_name, street, postal, planning_area = random.choice(_ORCHARD_LOCATIONS)
    level = random.randint(1, 40)
    unit = random.randint(1, 30)
    street_line = f"{street} #{level:02d}-{unit:02d} ({building_name})"
    return CardAddress(
        country="Singapore",
        city=planning_area,
        street_line=street_line,
        postal_code=postal,
    )
