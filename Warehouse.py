from Inputs import input_product, input_price, input_quantity
from dataclasses import dataclass
from colorama import Fore, Back, Style


@dataclass
class ProductInfo:
    price: float
    quantity: int


class Warehouse:
    def __init__(self):
        self._products = {
            "Пончик": ProductInfo(price=1.99, quantity=100),
            "Сочник": ProductInfo(price=2.99, quantity=50),
            "Сметанник": ProductInfo(price=2.50, quantity=42),
        }

    @property
    def products(self):
        if self._products:
            print(f"\n{Back.YELLOW}{Fore.BLACK}Товары на складе:")
            for i, (product, info) in enumerate(self._products.items(), 1):
                print(
                    f"{i}. Товар: {product}. "
                    f"Цена: {info.price} BYN. "
                    f"Количество: {info.quantity}."
                )
            print(Style.RESET_ALL)
        else:
            print(f"\n{Back.RED}{Fore.BLACK}Нет товаров на складе\n{Style.RESET_ALL}")

    def add(self, product: str, price: float, quantity: int):
        if product in self._products:
            raise ValueError
        if price <= 0 or quantity <= 0:
            raise ValueError
        self._products[product] = ProductInfo(price=round(price, 2), quantity=quantity)

    def remove(self, product: str):
        if product not in self._products:
            raise ValueError
        del self._products[product]

    def set_quantity(self, product: str, quantity: int):
        if product not in self._products or quantity <= 0:
            raise ValueError
        self._products[product].quantity = quantity

    def set_price(self, product: str, price: float):
        if product not in self._products or price <= 0:
            raise ValueError
        self._products[product].price = round(price, 2)

    def add_product(self):
        product = input_product()
        try:
            self.add(product, input_price(), input_quantity())
            print(
                f"\n{Back.GREEN}{Fore.BLACK}"
                f"Товар {product} добавлен на склад\n{Style.RESET_ALL}"
            )
        except ValueError:
            print(
                f"\n{Back.RED}{Fore.BLACK}"
                f"Товар {product} уже есть на складе\n{Style.RESET_ALL}"
            )

    def remove_product(self):
        product = input_product()
        try:
            self.remove(product)
            print(
                f"\n{Back.GREEN}{Fore.BLACK}"
                f"Товар {product} убран со склада\n{Style.RESET_ALL}"
            )
        except ValueError:
            print(
                f"\n{Back.RED}{Fore.BLACK}"
                f"Товар {product} отсутствует на складе\n{Style.RESET_ALL}"
            )

    def change_quantity(self):
        product = input_product()
        try:
            self.set_quantity(product, input_quantity())
            print(
                f"\n{Back.GREEN}{Fore.BLACK}"
                f"Количество товара {product} изменено\n{Style.RESET_ALL}"
            )
        except ValueError:
            print(
                f"\n{Back.RED}{Fore.BLACK}"
                f"Товар {product} отсутствует на складе\n{Style.RESET_ALL}"
            )

    def change_price(self):
        product = input_product()
        try:
            self.set_price(product, input_price())
            print(
                f"\n{Back.GREEN}{Fore.BLACK}"
                f"Цена товара {product} изменена\n{Style.RESET_ALL}"
            )
        except ValueError:
            print(
                f"\n{Back.RED}{Fore.BLACK}"
                f"Товар {product} отсутствует на складе\n{Style.RESET_ALL}"
            )
