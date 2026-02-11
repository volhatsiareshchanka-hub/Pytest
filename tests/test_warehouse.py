import pytest

@pytest.mark.smoke
def test_sales_report(clean_cashier):
    clean_cashier.sales_report("Кофе", 2, 10)
    clean_cashier.sales_report("Кофе", 3, 15)

    assert clean_cashier._total_sales == 5
    assert clean_cashier._total_income == 25


@pytest.mark.regression
@pytest.mark.parametrize("qty", [1, 2, 5])
def test_sell_reduces(clean_cashier, qty):
    product = "Пончик"
    start_qty = clean_cashier._products[product].quantity
    qty = min(qty, start_qty - 1)

    clean_cashier.sell(product, qty)

    assert clean_cashier._products[product].quantity == start_qty - qty


@pytest.mark.regression
def test_sell_exact(clean_cashier):
    product = "Сочник"
    qty = clean_cashier._products[product].quantity

    clean_cashier.sell(product, qty)

    assert product not in clean_cashier._products


@pytest.mark.regression
def test_sell_raises(clean_cashier):
    product = "Пончик"
    qty = clean_cashier._products[product].quantity + 1

    with pytest.raises(ValueError):
        clean_cashier.sell(product, qty)
