products = {
    "apple": 20,
    "banana": 15,
    "orange": 25
}

product_name = input("Enter product name: ")

price = products[product_name]

print("Price:", price, "baht")

#KeyError

#ให้ลองกรอกสินค้าที่ไม่มีในลิสต์ mango มันควรจะต้องโชว์ Product not found.