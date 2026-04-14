from operations import *

while True:
    print("\n--- City Bazaar ---")
    print("1. Add Product")
    print("2. View Products")
    print("3. Update Product")
    print("4. Delete Product")
    print("5. Search Product ")
    print("6. Filter by Category ")
    print("7. Billing System ")
    print("8. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_product()
    elif choice == "2":
        view_products()
    elif choice == "3":
        update_product()
    elif choice == "4":
        delete_product()
    elif choice == "5":
        search_product()
    elif choice == "6":
        filter_by_category()
    elif choice == "7":
        billing_system()
    elif choice == "8":
        break
    else:
        print("Invalid choice")