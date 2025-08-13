# -*- coding: utf-8 -*-

class Product:
    def __init__(self, name, quantity):
        self.name = name
        self.quantity = quantity

class Store:
    def __init__(self):
        self.__products = []

    def add_product(self, name, quantity):
        self.__products.append(Product(name, quantity))

    def show_products(self):
        if not self.__products:
            print("ยังไม่มีสินค้าครับ")
        else:
            print("\nรายการสินค้า:")
            for idx, product in enumerate(self.__products, 1):
                print(f"{idx}. {product.name} - {product.quantity} ชิ้น")

def oop_program():
    print("\n--- ระบบ OOP Programming ---")
    store = Store()
    store.add_product("โน้ตบุ๊ก", 15)
    store.add_product("เมาส์", 50)
    store.show_products()


if __name__ == "__main__":
    oop_program()
