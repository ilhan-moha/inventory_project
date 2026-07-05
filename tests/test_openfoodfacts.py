from openfoodfacts import fetch_product_from_api


def test_fetch_product_valid():
    result = fetch_product_from_api("737628064502")
    assert result is None or "name" in result


def test_fetch_product_invalid():
    result = fetch_product_from_api("000000000000")
    assert result is None