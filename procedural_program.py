# -*- coding: utf-8 -*-

def procedural_program():
    product_list = []

    def add_product(product_list):
        name = input("ใส่ชื่อสินค้า: ")
        quantity = int(input("ใส่จำนวนสินค้า: "))
        product_list.append({"name": name, "quantity": quantity})

    def show_products(product_list):
        if not product_list:
            print("ยังไม่มีสินค้าครับ")
        else:
            print("\nรายการสินค้า:")
            for idx, product in enumerate(product_list, 1):
                print(f"{idx}. {product['name']} - {product['quantity']} ชิ้น")

    print("\n--- ระบบ Procedural Programming ---")
    add_product(product_list)
    add_product(product_list)
    show_products(product_list)


if __name__ == "__main__":
    procedural_program()
