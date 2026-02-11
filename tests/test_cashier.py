import sys
import pytest


@pytest.mark.smoke
@pytest.mark.parametrize(
    "product, qty",
    [
        ("Пончик", 1),
        ("Сочник", 2),
    ],
    ids=["sell_donut_1", "sell_sochnik_2"],
)
def test_sell_updates(clean_cashier, product, qty):
    if product not in clean_cashier._products:
        pytest.skip("Product not in this inventory set")

    start_qty = clean_cashier._products[product].quantity
    price = clean_cashier._products[product].price

    if qty >= start_qty:
        pytest.skip("This parametrized qty would remove product; tested separately")

    total = clean_cashier.sell(product, qty)

    assert clean_cashier._products[product].quantity == start_qty - qty
    assert total == price * qty
    assert clean_cashier._total_income == price * qty
    assert clean_cashier._sold_products[product].quantity == qty
    assert clean_cashier._sold_products[product].price == price * qty


@pytest.mark.regression
def test_sell_raises(clean_cashier):
    product = next(iter(clean_cashier._products.keys()))
    too_much = clean_cashier._products[product].quantity + 1

    with pytest.raises(ValueError) as e:
        clean_cashier.sell(product, too_much)

    assert "Not enough stock" in str(e.value)
    assert clean_cashier._sold_products == {}
    assert clean_cashier._total_income == 0


@pytest.mark.regression
@pytest.mark.parametrize(
    "bad_qty",
    ["abc", 0, -2, 2.5, None],
    ids=["qty_text", "qty_zero", "qty_negative", "qty_float", "qty_none"],
)
def test_sell_bad_quantity(clean_cashier, bad_qty):
    product = next(iter(clean_cashier._products.keys()))
    start_qty = clean_cashier._products[product].quantity

    with pytest.raises(ValueError):
        clean_cashier.sell(product, bad_qty)

    assert clean_cashier._products[product].quantity == start_qty
    assert clean_cashier._sold_products == {}
    assert clean_cashier._total_income == 0


@pytest.mark.regression
def test_sell_exact_quantity(clean_cashier):
    product = next(iter(clean_cashier._products.keys()))
    exact_qty = clean_cashier._products[product].quantity
    price = clean_cashier._products[product].price

    total = clean_cashier.sell(product, exact_qty)

    assert product not in clean_cashier._products
    assert total == price * exact_qty
    assert clean_cashier._total_income == price * exact_qty
    assert clean_cashier._sold_products[product].quantity == exact_qty


@pytest.mark.skip(reason="Functionality is not ready yet")
def test_report(clean_cashier):
    pass


@pytest.mark.xfail(reason="Such assert, what to do", strict=False)
def test_float():
    assert (0.1 + 0.2) == 0.3


@pytest.mark.skipif(sys.platform != "win32", reason="does not match level")
def test_windows():
    assert True
