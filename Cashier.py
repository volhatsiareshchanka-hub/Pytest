from Warehouse import Warehouse, ProductInfo
from Inputs import input_product, input_quantity
from colorama import Fore, Back, Style


class Cashier(Warehouse):
    def __init__(self):
        super().__init__()
        self._sold_products = {}
        self._total_sales = 0
        self._total_income = 0

    def __str__(self):
        if self._sold_products:
            header = f"\n{Back.YELLOW}{Fore.BLACK}Отчет за смену:\n"
            report_lines = []

            for i, (product, info) in enumerate(self._sold_products.items(), 1):
                report_lines.append(
                    f"{i}. Товар: {product}. "
                    f"Всего продано: {info.quantity}, "
                    f"на сумму: {info.price} BYN."
                )

            footer = (
                f"\n\nВсего продаж: {self._total_sales}. "
                f"Общая выручка: {self._total_income:.2f} BYN\n{Style.RESET_ALL}"
            )
            return header + "\n".join(report_lines) + footer

        return f"\n{Back.RED}{Fore.BLACK}Продажи отсутствуют\n{Style.RESET_ALL}"

    def sell(self, product: str, quantity: int) -> float:
        if product not in self._products:
            raise ValueError("Product not found")

        if not isinstance(quantity, int) or quantity <= 0:
            raise ValueError("Invalid quantity")

        stock = self._products[product].quantity
        unit_price = self._products[product].price

        if quantity > stock:
            raise ValueError("Not enough stock")

        total_price = unit_price * quantity

        if quantity == stock:
            del self._products[product]
        else:
            self._products[product].quantity -= quantity

        self.sales_report(product, quantity, total_price)
        return total_price

    def sell_product(self):
        product = input_product()

        if product not in self._products:
            print(
                f"\n{Back.RED}{Fore.BLACK}"
                f"Товар {product} отсутствует на складе\n{Style.RESET_ALL}"
            )
            return

        quantity = input_quantity()

        try:
            total_price = self.sell(product, quantity)

            if product not in self._products:
                print(
                    f"\n{Back.GREEN}{Fore.BLACK}"
                    f"Товар {product} продан в количестве {quantity}\n"
                    f"Общая стоимость: {total_price} BYN\n"
                    f"ТОВАР ЗАКОНЧИЛСЯ НА СКЛАДЕ\n{Style.RESET_ALL}"
                )
            else:
                print(
                    f"\n{Back.GREEN}{Fore.BLACK}"
                    f"Товар {product} продан в количестве {quantity}\n"
                    f"Общая стоимость: {total_price} BYN\n"
                    f"Остаток на складе: {self._products[product].quantity}\n"
                    f"{Style.RESET_ALL}"
                )
        except ValueError:
            print(
                f"\n{Back.RED}{Fore.BLACK}"
                f"Количество {quantity} превышает остаток на складе\n{Style.RESET_ALL}"
            )

    def sales_report(self, product, quantity, total_price):
        self._total_sales += quantity
        self._total_income += total_price

        if product not in self._sold_products:
            self._sold_products[product] = ProductInfo(price=total_price, quantity=quantity)
        else:
            self._sold_products[product].price += total_price
            self._sold_products[product].quantity += quantity
