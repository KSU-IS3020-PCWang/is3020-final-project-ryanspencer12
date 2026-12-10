def load_inventory(file_name):
    inventory = []
    try:
        with open(file_name, "r") as inv_file:
            header = inv_file.readline()
            for line in inv_file:
                parts = line.strip().split(",")
                item_dict = {
                    "item": parts[0],
                    "category": parts[1],
                    "quantity": int(parts[2]),
                    "checked_out": int(parts[3]),
                    "reorder_level": int(parts[4])
                }
                inventory.append(item_dict)
    except FileNotFoundError:
        print("File not found.")
    return inventory


def save_inventory(file_name, inventory):
    with open(file_name, "w") as inv_file:
        inv_file.write("item,category,quantity,checked_out,reorder_level\n")
        for item_dict in inventory:
            line = (
                item_dict["item"] + "," +
                item_dict["category"] + "," +
                str(item_dict["quantity"]) + "," +
                str(item_dict["checked_out"]) + "," +
                str(item_dict["reorder_level"]) + "\n"
            )
            inv_file.write(line)
    print("Inventory saved.")


def display_inventory(inventory):
    for item_dict in inventory:
        print(
            f"Item: {item_dict['item']} | Category: {item_dict['category']} | "
            f"In stock: {item_dict['quantity']} | Checked out: {item_dict['checked_out']} | "
            f"Reorder level: {item_dict['reorder_level']}"
        )


def add_inventory_item(inventory):
    item_name = input("Enter item name: ").strip()
    category = input("Enter category: ").strip()
    try:
        quantity = int(input("Enter quantity in stock: ").strip())
        checked_out = int(input("Enter checked out count: ").strip())
        reorder_level = int(input("Enter reorder level: ").strip())
        new_item = {
            "item": item_name,
            "category": category,
            "quantity": quantity,
            "checked_out": checked_out,
            "reorder_level": reorder_level
        }
        inventory.append(new_item)
        print("Item added.")
    except ValueError:
        print("Please enter valid whole numbers for quantities.")


def update_checkout_status(inventory):
    item_name = input("Enter item name to update: ").strip()
    action = input("Type checkout or return: ").strip()
    try:
        amount = int(input("Enter number of items: ").strip())
    except ValueError:
        print("Please enter a valid number.")
        return

    found = False
    for item_dict in inventory:
        if item_dict["item"] == item_name:
            found = True
            if action == "checkout":
                if amount <= item_dict["quantity"]:
                    item_dict["quantity"] = item_dict["quantity"] - amount
                    item_dict["checked_out"] = item_dict["checked_out"] + amount
                    print("Checkout updated.")
                else:
                    print("Not enough items in stock.")
            elif action == "return":
                if amount <= item_dict["checked_out"]:
                    item_dict["checked_out"] = item_dict["checked_out"] - amount
                    item_dict["quantity"] = item_dict["quantity"] + amount
                    print("Return updated.")
                else:
                    print("Return amount is more than checked out.")
            else:
                print("Invalid action.")

    if not found:
        print("Item not found.")


def find_low_inventory(inventory):
    low_items = []
    for item_dict in inventory:
        if item_dict["quantity"] < item_dict["reorder_level"]:
            low_items.append(item_dict)
            print(f"Low stock alert: {item_dict['item']} ({item_dict['quantity']} left)")
    return low_items


def write_summary_report(file_name, inventory):
    total_items = len(inventory)
    total_in_stock = 0
    total_checked_out = 0
    low_count = 0

    for item_dict in inventory:
        total_in_stock = total_in_stock + item_dict["quantity"]
        total_checked_out = total_checked_out + item_dict["checked_out"]
        if item_dict["quantity"] < item_dict["reorder_level"]:
            low_count = low_count + 1

    with open(file_name, "w") as summary_file:
        summary_file.write("Studio Costume Inventory Summary\n")
        summary_file.write(f"Total unique items: {total_items}\n")
        summary_file.write(f"Total items in stock: {total_in_stock}\n")
        summary_file.write(f"Total items checked out: {total_checked_out}\n")
        summary_file.write(f"Low inventory items: {low_count}\n")

    print("Summary report saved.")


file_name = "studio_inventory.csv"
inventory = load_inventory(file_name)

choice = ""
while choice != "7":
    print("\n--- Dance Costume Inventory Menu ---")
    print("1. Display inventory")
    print("2. Add inventory item")
    print("3. Update checkout/return")
    print("4. Check low inventory")
    print("5. Write summary report")
    print("6. Save inventory")
    print("7. Quit")

    choice = input("Enter choice (1-7): ").strip()

    if choice == "1":
        display_inventory(inventory)
    elif choice == "2":
        add_inventory_item(inventory)
    elif choice == "3":
        update_checkout_status(inventory)
    elif choice == "4":
        find_low_inventory(inventory)
    elif choice == "5":
        write_summary_report("studio_summary.txt", inventory)
    elif choice == "6":
        save_inventory(file_name, inventory)
    elif choice == "7":
        save_inventory(file_name, inventory)
        print("Goodbye!")
    else:
        print("Invalid choice.")

