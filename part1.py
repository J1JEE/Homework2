#สร้าง product_list เริ่มต้น (ว่าง)
product_list = {}

def add_product(product_list, product_name=None, product_quantity=None):
    if product_name is None:
        product_name = input("Enter product Name: ")
    if product_quantity is None:
        product_quantity = int(input("Enter Product Quantity: "))
    if product_name in product_list:
        product_list[product_name] += product_quantity
    else:
        product_list[product_name] = product_quantity
    print(f"Added {product_quantity} units of {product_name}")

def show_products(product_list):
    if not product_list:
        print("No products in the list.")
    else:
        print("Product List:")
        for key in product_list.keys():
            print(f"- {key} : {product_list[key]} Units")
    print("End of Product List")

# ตัวอย่างการเรียกใช้งาน
add_product(product_list, "BoilEase Kettle", 10)
add_product(product_list, "ChefMate Knife Set", 20)
add_product(product_list, "QuickToast Grill", 15)
add_product(product_list)  
add_product(product_list)  
show_products(product_list)