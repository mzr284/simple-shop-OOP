import random

all_users = []
all_sellers = []
all_products = []
all_paymnets = []
all_accounts = []


class User:
    def __init__(self, username, phone_number, city):
        self.__username = username
        self.__phone_number = phone_number
        self.__list_all_account = []
        self.__product_bought = []
        self.__city = city
        self.__curr_acount = None
        if self not in all_users:
            all_users.append(self)

    def get_username(self):
        return self.__username

    def create_account(self, amount_start):
        account = Account(self, amount_start)
        self.__list_all_account.append(account)

    def change_the_current(self, number):
        self.__curr_acount = self.__list_all_account[number - 1]

    def buy_product(self, pk_of_product):
        product = None
        for product_ in all_products:
            if product_.get_pk() == pk_of_product:
                product = product_
                break
        if product is None:
            print("Your goal product not found")
            return 0

        if self.__curr_acount is None:
            print("Please choose a account")
            return 0
        price = product.get_price()
        seller = product.get_malek()
        account_seller = seller.get_account()
        if account_seller is None:
            print("Seller don't choose any account")
            return 0
        self.__curr_acount.change_or_amount(-1 * price)
        seller_account = seller.get_account()
        seller_account.change_or_amount(price)
        self.__product_bought.append(product)
        payment = Payment(self.__curr_acount, seller_account, price)


class Seller:
    def __init__(self, username, phone_number, city):
        self.__username = username
        self.__phone_number = phone_number
        self.__list_all_account = []
        self.__product_for_sell = []
        self.__city = city
        self.__curr_acount = None
        if self not in all_sellers:
            all_sellers.append(self)

    def get_username(self):
        return self.__username

    def create_account(self, amount_start):
        account = Account(self, amount_start)
        self.__list_all_account.append(account)

    def create_product(self, pk, price):
        product = Product(pk, self, price)
        self.__product_for_sell.append(product)

    def change_the_current(self, number):
        self.__curr_acount = self.__list_all_account[number - 1]

    def get_account(self):
        return self.__curr_acount


class Product:
    def __init__(self, pk, malek, price):
        self.__pk = pk
        self.__malek = malek
        self.__price = price
        if self not in all_products:
            all_products.append(self)

    def get_pk(self):
        return self.__pk

    def change_the_malek(self, malek=None):
        self.__malek = malek

    def get_price(self):
        return self.__price

    def get_malek(self):
        return self.__malek


class Payment:
    def __init__(self, sender_acoount, receiver_account, price):
        self.__sender_acoount = sender_acoount
        self.__receiver_account = receiver_account
        self.__price = price
        if self not in all_paymnets:
            all_paymnets.append(self)

    def get_sender(self):
        return self.__sender_acoount.get_malek().get_username()

    def get_receiver(self):
        return self.__receiver_account.get_malek().get_username()

    def create_contract(self):
        print(f"({self.get_sender()} -> {self.get_receiver()}) : {self.__price}")


class Account:
    def __init__(self, malek, amount):
        self.__malek = malek
        self.__amount = amount
        if self not in all_accounts:
            all_accounts.append(self)

    def change_or_amount(self, amount):
        if amount < 0 and -1 * amount > self.__amount:
            print("this accoun don't enough money")
            return 0
        self.__amount += amount

    def get_amount(self):
        return self.__amount

    def get_malek(self):
        return self.__malek


user1 = User('mohammad', '09120001122', 'Gonabad')
seller1 = Seller('ali123', '09150001123', 'Tehran')
seller1.create_product('1', 80)
seller1.create_account(1000)
user1.create_account(1000)
user1.change_the_current(1)
seller1.change_the_current(1)
user1.buy_product('1')
