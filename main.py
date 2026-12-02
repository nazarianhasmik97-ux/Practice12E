from Workshop.costs import order_total
from Workshop.display import show_order


def main():
    order = [
        {"item": "soup", "price": 3, "quantity": 2},
        {"item": "bread", "price": 2, "quantity": 1}
    ]

    while True:
        choice = input("1 Show, 2 Total, 0 Exit: ")

        if choice == "0":
            break
        elif choice == "1":
            show_order(order)
        elif choice == "2":
            print(order_total(order))
        else:
            print("Unknown choice")


if __name__ == "__main__":
    main()