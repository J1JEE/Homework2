class OnlineShop:
    def __init__(self, name, url):
        self.name = name
        self.url = url
        self.products = []
        self.__order_counter = 0  # Private counter for generating order IDs

    def add_product(self, product):
        product.online_shop = self  # Set reference back to shop
        self.products.append(product)
        print(f"Added {product.name} to {self.name}'s catalog")

    def addingItemsToCart(self, customer, product, quantity):
        if product in self.products:
            cart_item = {"product": product, "quantity": quantity}
            customer.cart.append(cart_item)
            print(f"Added {quantity} x {product.name} to {customer.name}'s cart")
        else:
            print("Product not found in this shop")

    def checkOut(self, customer):
        if not customer.cart:
            print("Cart is empty")
            return None
        
        self.__order_counter += 1
        order_id = f"ORD{self.__order_counter:04d}"
        
        total_price = sum(item["product"].price * item["quantity"] 
                         for item in customer.cart)
        
        order = {
            "order_id": order_id,
            "items": customer.cart.copy(),
            "total_price": total_price,
            "status": "Processing"
        }
        
        customer.past_orders.append(order)
        customer.cart.clear()
        
        print(f"Order {order_id} completed. Total: ${total_price:.2f}")
        return order_id

    def orderTracking(self, customer, order_id):
        for order in customer.past_orders:
            if order["order_id"] == order_id:
                print(f"Order {order_id} Status: {order['status']}")
                print("Items:")
                for item in order["items"]:
                    print(f"- {item['quantity']}x {item['product'].name}")
                print(f"Total: ${order['total_price']:.2f}")
                return
        print("Order not found")

class Product:
    def __init__(self, name, description, price):
        self.name = name
        self.description = description
        self.price = price
        self.online_shop = None

    def __str__(self):
        return f"{self.name} - ${self.price:.2f}"

class Customer:
    def __init__(self, name, email, address):
        self.name = name
        self.email = email
        self.address = address
        self.cart = []
        self.past_orders = []

    def show_cart(self):
        if not self.cart:
            print("Cart is empty")
        else:
            print(f"{self.name}'s Cart:")
            total = 0
            for item in self.cart:
                subtotal = item["product"].price * item["quantity"]
                total += subtotal
                print(f"- {item['quantity']}x {item['product'].name}: ${subtotal:.2f}")
            print(f"Total: ${total:.2f}")

# ตัวอย่างการใช้งาน
shop = OnlineShop("Gadget World", "www.gadgetworld.com")
mouse = Product("Gaming Mouse Pro X", "High-DPI Gaming Mouse", 69.99)
keyboard = Product("Mechanical Keyboard", "RGB Mechanical Keyboard", 129.99)
Graphics_Card = Product("RTX 3080", "High-end Graphics Card", 699.99)


shop.add_product(mouse)
shop.add_product(keyboard)
shop.add_product(Graphics_Card)


customer = Customer("Jaolin Llhelm", "Llhelm_J@gmail.com", "Southport St")
shop.addingItemsToCart(customer, mouse, 1)
shop.addingItemsToCart(customer, keyboard, 1)
shop.addingItemsToCart(customer, Graphics_Card, 1)

customer.show_cart()
order_id = shop.checkOut(customer)
shop.orderTracking(customer, order_id)