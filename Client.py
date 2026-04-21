import xmlrpc.client

def main():
    client = xmlrpc.client.ServerProxy("http://localhost:8000/", allow_none=True)

    while True:
        print("\n1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "5":
            print("Exiting...")
            break

        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        if choice == "1":
            print("Result =", client.add(a, b))
        elif choice == "2":
            print("Result =", client.subtract(a, b))
        elif choice == "3":
            print("Result =", client.multiply(a, b))
        elif choice == "4":
            print("Result =", client.divide(a, b))
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()