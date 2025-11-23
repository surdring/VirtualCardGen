from virtual_card.address_generator import generate_singapore_orchard_address


def test_generate_singapore_orchard_address_basic_fields() -> None:
    addr = generate_singapore_orchard_address()
    assert addr.country == "Singapore"
    assert addr.city
    assert addr.street_line
    assert addr.postal_code
    assert len(addr.postal_code) == 6
    assert addr.postal_code.isdigit()
