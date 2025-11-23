from virtual_card.card_generator import (
    generate_card_number,
    generate_cvv,
    generate_expiry,
    set_random_seed,
)


def test_generate_card_number_length_and_digits() -> None:
    set_random_seed(123)
    number = generate_card_number()
    assert len(number) == 16
    assert number.isdigit()


def test_generate_cvv_length_and_digits() -> None:
    set_random_seed(123)
    cvv = generate_cvv()
    assert len(cvv) == 3
    assert cvv.isdigit()


def test_generate_expiry_format() -> None:
    set_random_seed(123)
    expiry = generate_expiry()
    assert len(expiry) == 5
    assert expiry[2] == "/"
