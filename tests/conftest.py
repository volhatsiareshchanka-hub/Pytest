import pytest

# @pytest.fixture(scope="function", autouse=True, params=[1, 2])
# def set_and_tear(request):
#     print(f"Before yield{request.param}")
#     yield
#     print("After yield")

# @pytest.fixture(scope="function")
# def username():
#     return "testuser"

# @pytest.fixture(scope="function", autouse=True)
# def db_connection():
#     return "mock_db"
#     # print("Establishing database connection")
#     # yield
#     # print("Closing database connection")

# @pytest.fixture(scope = "function", autouse = True)
# def data():
#     data = [1, 2]
#     print("Before yield")
#     yield data
#     print("Cleanup")

# @pytest.fixture(scope = "module", autouse = True, params=[1, 2])
# def data():
#     return [1, 2, 3]


# @pytest.fixture(autouse=True)
# def start_test():
#     print("Starting tests")


# import pytest
#
# @pytest.fixture
# def some_fixture():
#     print("running some fixture")

import pytest
from Warehouse import Warehouse
from Cashier import Cashier

@pytest.fixture
def warehouse():
    return Warehouse()


@pytest.fixture
def cashier():
    return Cashier()


@pytest.fixture
def clean_cashier(cashier):
    cashier._sold_products = {}
    cashier._total_sales = 0
    cashier._total_income = 0
    return cashier




