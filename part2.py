class Product:
    def __init__(self, name, quantity):
        self.name = name
        self.quantity = quantity

    def __str__(self):
        return f"{self.name} - {self.quantity} Units"

class Store:
    def __init__(self):
        # สร้าง product_list เริ่มต้น (ว่าง)
        self.product_list = {}

    def add_product(self, name, quantity):
        product = Product(name, quantity)
        self.product_list[product.name] = product
        print(f"{product.name} {product.quantity} Units added to the list.")

    def show_products(self):
        if not self.product_list:
            print("No products in the list.")
        else:
            print("Product List:")
            for product in self.product_list.values():
                print(f"- {product.name} : {product.quantity} Units")

#   ตัวอย่างการทดสอบโปรแกรม
my_store = Store()
my_store.add_product("Laptop", 15)
my_store.add_product("Mouse", 50)
my_store.add_product("Keyboard", 30)
my_store.add_product("Monitor", 25)
my_store.add_product("Power", 10)
my_store.add_product("Graphics", 35)
my_store.show_products()