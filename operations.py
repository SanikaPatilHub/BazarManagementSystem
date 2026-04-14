from db import get_connection


def add_product():
    conn = get_connection()
    cursor = conn.cursor()

    name = input("Enter name: ")
    category = input("Enter category: ")
    price = float(input("Enter price: "))
    qty = float(input("Enter quantity: "))
    unit = input("Enter unit (kg/litre/pcs): ")

    cursor.execute(
        "INSERT INTO products (name, category, price, quantity, unit) VALUES (%s, %s, %s, %s, %s)",
        (name, category, price, qty, unit)
    )

    conn.commit()
    conn.close()
    print(" Product Added")



def view_products():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM products")
    data = cursor.fetchall()

    if not data:
        print("No products available")
    else:
        print("\n--- Product List ---")
        for row in data:
            print(f"{row[1]} | {row[2]} | ₹{row[3]} | {row[4]} {row[5]}")

    conn.close()



def update_product():
    conn = get_connection()
    cursor = conn.cursor()

    name = input("Enter product name: ")
    price = float(input("Enter new price: "))

    cursor.execute(
        "UPDATE products SET price = %s WHERE name = %s",
        (price, name)
    )

    conn.commit()

    if cursor.rowcount == 0:
        print("Product not found")
    else:
        print(" Updated")

    conn.close()



def delete_product():
    conn = get_connection()
    cursor = conn.cursor()

    name = input("Enter product name: ")

    cursor.execute(
        "DELETE FROM products WHERE name = %s",
        (name,)
    )

    conn.commit()

    if cursor.rowcount == 0:
        print(" Product not found")
    else:
        print(" Deleted")

    conn.close()


def search_product():
    conn = get_connection()
    cursor = conn.cursor()

    name = input("Enter product name: ")

    cursor.execute(
        "SELECT * FROM products WHERE name = %s",
        (name,)
    )

    result = cursor.fetchone()

    if result:
        print(f"Found: {result[1]} | {result[2]} | ₹{result[3]} | {result[4]} {result[5]}")
    else:
        print(" Not found")

    conn.close()


def filter_by_category():
    conn = get_connection()
    cursor = conn.cursor()

    category = input("Enter category: ")

    cursor.execute(
        "SELECT * FROM products WHERE category = %s",
        (category,)
    )

    results = cursor.fetchall()

    if results:
        print("\n--- Filtered Products ---")
        for r in results:
            print(f"{r[1]} | {r[2]} | ₹{r[3]} | {r[4]} {r[5]}")
    else:
        print(" No products found")

    conn.close()


def billing_system():
    conn = get_connection()
    cursor = conn.cursor()

    cart = []
    total = 0

    while True:
        name = input("Enter product name (or 'done' to finish): ")

        if name.lower() == "done":
            break

        cursor.execute(
            "SELECT name, price, quantity, unit FROM products WHERE name = %s",
            (name,)
        )
        product = cursor.fetchone()

        if product:
            available_qty = product[2]
            unit = product[3]

            qty = float(input(f"Enter quantity in {unit} (Available: {available_qty}): "))

            if qty > available_qty:
                print(" Not enough stock")
                continue

            price = product[1]
            cost = price * qty

            cursor.execute(
                "UPDATE products SET quantity = quantity - %s WHERE name = %s",
                (qty, name)
            )

            cart.append((product[0], qty, cost, unit))
            total += cost

        else:
            print(" Product not found")

    conn.commit()

    print("\n --- BILL ---")
    for item in cart:
        print(f"{item[0]} | {item[1]} {item[3]} | ₹{item[2]}")

    print(f"\n Total Amount: ₹{total}")

    conn.close()