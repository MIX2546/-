# -*- coding: utf-8 -*-
import uuid

class ProductOnline:
    def __init__(self, name, description, price, online_shop):
        self.name = name
        self.description = description
        self.price = price
        self.online_shop = online_shop

class Customer:
    def __init__(self, name, email, address):
        self.name = name
        self.email = email
        self.address = address
        self.__cart = []
        self.__past_orders = []

    @property
    def cart(self):
        return self.__cart

    @property
    def past_orders(self):
        return self.__past_orders

    def add_to_cart(self, product, quantity):
        self.__cart.append({"product": product, "quantity": quantity})

    def add_order(self, order):
        self.__past_orders.append(order)

    def clear_cart(self):
        self.__cart = []

class OnlineShop:
    def __init__(self, name, url):
        self.name = name
        self.url = url
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def addingItemsToCart(self, customer, product, quantity):
        customer.add_to_cart(product, quantity)
        print(f"เพิ่ม {quantity} x {product.name} ลงตะกร้าของ {customer.name} แล้ว")

    def checkOut(self, customer):
        if not customer.cart:
            print("ตะกร้าว่าง ไม่สามารถชำระเงินได้")
            return

        total = 0
        items = []
        for item in customer.cart:
            product = item["product"]
            quantity = item["quantity"]
            subtotal = product.price * quantity
            total += subtotal
            items.append({
                "name": product.name,
                "quantity": quantity,
                "price_per_unit": product.price,
                "subtotal": subtotal
            })

        order_id = str(uuid.uuid4())
        customer.add_order({"order_id": order_id, "items": items, "total_price": total})
        customer.clear_cart()

        print(f"\nชำระเงินเรียบร้อย! รหัสคำสั่งซื้อ: {order_id}")
        print(f"ราคารวม: {total:.2f} บาท")

    def orderTracking(self, customer, order_id):
        for order in customer.past_orders:
            if order["order_id"] == order_id:
                print(f"\nรหัสคำสั่งซื้อ: {order_id}")
                for item in order["items"]:
                    print(f"{item['quantity']} x {item['name']} @ {item['price_per_unit']} บาท = {item['subtotal']} บาท")
                print(f"ราคารวม: {order['total_price']} บาท")
                return
        print("ไม่พบคำสั่งซื้อ")

def online_shop_program():
    print("\n--- ระบบร้านค้าออนไลน์ ---")
    shop = OnlineShop("โลกแก็ดเจ็ต", "www.gadgetworld.com")

    p1 = ProductOnline("เมาส์เกมมิ่ง Pro X", "เมาส์ความแม่นยำสูง", 1500.0, shop)
    p2 = ProductOnline("คีย์บอร์ด Mechanical MK-7", "คีย์บอร์ด RGB", 2800.0, shop)

    shop.add_product(p1)
    shop.add_product(p2)

    customer = Customer("อนุชา บุญมี", "anucha@example.com", "123 ถนนหลัก กรุงเทพฯ")

    shop.addingItemsToCart(customer, p1, 2)
    shop.addingItemsToCart(customer, p2, 1)

    shop.checkOut(customer)

    last_order_id = customer.past_orders[0]["order_id"]
    shop.orderTracking(customer, last_order_id)


if __name__ == "__main__":
    online_shop_program()
