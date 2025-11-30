import csv
from datetime import datetime

TAX_RATE = 0.06 


def load_flowers(filename):
    """Load flower arrangements from a CSV file into a list of dicts."""
    flowers = []
    try:
        with open(filename, newline='') as file:
            reader = csv.reader(file)
            for row in reader:
                name, price = row
                flowers.append({"name": name, "price": float(price)})
    except FileNotFoundError:
        print("ERROR: flower.csv file not found.")
        exit()
    return flowers


def display_flowers(flowers):
    """Display the flower list with option numbers."""
    print("\nAvailable Flower Arrangements:")
    print("--------------------------------")
    for i, item in enumerate(flowers, start=1):
        print(f"{i}. {item['name']} - ${item['price']:.2f}")


def get_customer_info():
    """Collect customer information and generate a customer ID."""
    print("\nEnter Customer Information")
    print("---------------------------")
    first = input("First Name: ")
    last = input("Last Name: ")
    street = input("Street Address: ")
    city = input("City: ")
    state = input("State: ")
    email = input("Email: ")
    phone = input("Phone: ")

    customer_id = last[:3].upper() + datetime.now().strftime("%H%M%S")

    return {
        "first": first,
        "last": last,
        "street": street,
        "city": city,
        "state": state,
        "email": email,
        "phone": phone,
        "customer_id": customer_id
    }


def get_delivery_info():
    """Collect delivery information."""
    print("\nEnter Delivery Information")
    print("---------------------------")
    dname = input("Delivery Name: ")
    dstreet = input("Delivery Street Address: ")
    dcity = input("Delivery City: ")
    dstate = input("Delivery State: ")
    ddate = input("Delivery Date (MM-DD-YYYY): ")

    return {
        "dname": dname,
        "dstreet": dstreet,
        "dcity": dcity,
        "dstate": dstate,
        "ddate": ddate
    }


def write_order_to_file(customer, delivery, order_item, tax, total):
    """Write the order to a text file named with customer's last name + date."""
    filename = f"{customer['last']}-{delivery['ddate']}.txt"
    with open(filename, "w") as file:
        file.write("Flower Order Receipt\n")
        file.write("======================\n\n")

        file.write("Customer Information:\n")
        file.write(f"Name: {customer['first']} {customer['last']}\n")
        file.write(f"Address: {customer['street']}, {customer['city']}, {customer['state']}\n")
        file.write(f"Email: {customer['email']}\n")
        file.write(f"Phone: {customer['phone']}\n")
        file.write(f"Customer ID: {customer['customer_id']}\n\n")

        file.write("Delivery Information:\n")
        file.write(f"Name: {delivery['dname']}\n")
        file.write(f"Address: {delivery['dstreet']}, {delivery['dcity']}, {delivery['dstate']}\n")
        file.write(f"Delivery Date: {delivery['ddate']}\n\n")

        file.write("Order Details:\n")
        file.write(f"Flower Arrangement: {order_item['name']}\n")
        file.write(f"Cost: ${order_item['price']:.2f}\n")
        file.write(f"Tax: ${tax:.2f}\n")
        file.write(f"Total: ${total:.2f}\n")

    print(f"\nOrder saved to file: {filename}")


def main():
    flowers = load_flowers("flower.csv")
    display_flowers(flowers)
    choice = int(input("\nEnter the number of the flower arrangement you want: "))
    order_item = flowers[choice - 1]
    customer = get_customer_info()
    delivery = get_delivery_info()
    tax = order_item["price"] * TAX_RATE
    total = order_item["price"] + tax
    print("\nORDER SUMMARY")
    print("==============")
    print(f"Customer: {customer['first']} {customer['last']}")
    print(f"Flower Arrangement: {order_item['name']}")
    print(f"Cost: ${order_item['price']:.2f}")
    print(f"Tax: ${tax:.2f}")
    print(f"Total: ${total:.2f}")

    write_order_to_file(customer, delivery, order_item, tax, total)


if __name__ == "__main__":
    main()
#Jeurink isys 110 project
