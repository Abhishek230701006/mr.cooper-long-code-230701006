print ("seller")
class product:
    def __init__(self, stock_name, Stock_price, Stock_quantity):
        self.stock_name = stock_name
        self.Stock_price = Stock_price
        self.Stock_quantity = Stock_quantity
    def updateStock(self, stock_name, Stock_price, Stock_quantity):
        self.stock_name = stock_name
        self.Stock_price = Stock_price
        self.Stock_quantity = Stock_quantity
        return f"Stock updated: {self.stock_name}, Price: {self.Stock_price}, Quantity: {self.Stock_quantity}"

    def applyDiscount(self, Stock_price):
        self.Stock_price = Stock_price
        return f"Discount applied. New price: {self.Stock_price}"

    def getDetails(self):
        return f"Product: {self.stock_name}, Price: {self.Stock_price}, Quantity: {self.Stock_quantity}"
s_name = input("Enter product name: ")
s_price = float(input("Enter product price: "))     
s_quantity = int(input("Enter product quantity: "))

product = product(s_name, s_price, s_quantity)
print(product.getDetails())
print(product.applyDiscount(s_price * 0.9))
print("\n")

print("User")
class cart:
    def __init__(self):
        self.items = []

    def addItem(self, product, quantity):
        if quantity <= product.Stock_quantity:
            self.items.append((product, quantity))
            product.Stock_quantity -= quantity
            return f"Added {quantity} of {product.stock_name} to cart."
        else:
            return f"Not enough stock for {product.stock_name}. Available: {product.Stock_quantity}"

    def getCartDetails(self):
        details = "Cart Details:\n"
        for item in self.items:
            details += f"{item[1]} x {item[0].stock_name} at rs{item[0].Stock_price} each\n"
        return details
cart = cart()
product_quantity=int(input("Enter the number of products to add:"))
print(cart.addItem(product, product_quantity)) 
print(cart.getCartDetails())

class order:
    def __init__(self, cart):
        self.cart = cart
        self.total_amount = self.calculateTotal()

    def calculateTotal(self):
        total = 0
        for item in self.cart.items:
            total += item[1] * item[0].Stock_price
        return total

    def getOrderDetails(self):
        return f"Order Details:\n{self.cart.getCartDetails()}Total Amount: {self.total_amount}"
    
order = order(cart)
print(order.getOrderDetails())      

class payment:  
    def __init__(self, order):
        self.order = order

    def processPayment(self, payment_method):
        return f"Payment of rs{self.order.total_amount} paid using {payment_method}."
payment = payment(order)
print("\n")
payment_method = input("Enter payment method: ")
print(payment.processPayment(payment_method))    
