"""Shared US names and address data, aligned with cursor-auto-fill.user.js.

These lists mirror the userscript so that Python generators and the
Tampermonkey script stay in sync.
"""

FIRST_NAMES = [
    "James",
    "John",
    "Robert",
    "Michael",
    "William",
    "David",
    "Richard",
    "Joseph",
    "Thomas",
    "Charles",
]

LAST_NAMES = [
    "Smith",
    "Johnson",
    "Williams",
    "Brown",
    "Jones",
    "Garcia",
    "Miller",
    "Davis",
    "Rodriguez",
    "Martinez",
]

STREETS = [
    "Main St",
    "Oak Ave",
    "Pine St",
    "Maple Ave",
    "Cedar St",
    "Elm St",
    "Washington St",
    "Lake St",
    "Hill St",
    "Park Ave",
]

US_CITIES = [
    {"name": "New York", "state": "New York", "zip": "10001"},
    {"name": "Los Angeles", "state": "California", "zip": "90001"},
    {"name": "Chicago", "state": "Illinois", "zip": "60601"},
    {"name": "Houston", "state": "Texas", "zip": "77001"},
    {"name": "Phoenix", "state": "Arizona", "zip": "85001"},
    {"name": "Philadelphia", "state": "Pennsylvania", "zip": "19101"},
    {"name": "San Antonio", "state": "Texas", "zip": "78201"},
    {"name": "San Diego", "state": "California", "zip": "92101"},
    {"name": "Dallas", "state": "Texas", "zip": "75201"},
    {"name": "San Jose", "state": "California", "zip": "95101"},
]
