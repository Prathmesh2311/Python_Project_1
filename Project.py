print("===== Welcome to Car Rental Service =====")
print("We provide premium cars on rent.\n")

orders = []  # store all selected cars

while True:
    print('''Main Menu
1. Sedan
2. SUV
3. Hatchback
4. Generate Bill
5. Exit''')

    choice = int(input("Enter your choice: "))

    # Sedan section
    if choice == 1:
        print('''Sedan Cars:
1. Audi A6 - ₹10000/hr
2. BMW 5 Series - ₹15000/hr
3. Mercedes E-Class - ₹20000/hr
4. Back''')
        c = int(input("Choose car: "))
        if c == 1:
            car, rate = "Audi A6", 10000
        elif c == 2:
            car, rate = "BMW 5 Series", 15000
        elif c == 3:
            car, rate = "Mercedes E-Class", 20000
        elif c == 4:
            continue
        else:
            print("Invalid choice!")
            continue

        hrs = int(input("Enter hours to rent: "))
        total = rate * hrs
        orders.append([car, rate, hrs, total])
        print(f"{car} added! Total: ₹{total}")

    # SUV section
    elif choice == 2:
        print('''SUV Cars:
1. Fortuner - ₹12000/hr
2. Range Rover - ₹25000/hr
3. Lamborghini Urus - ₹35000/hr
4. Back''')
        c = int(input("Choose car: "))
        if c == 1:
            car, rate = "Fortuner", 12000
        elif c == 2:
            car, rate = "Range Rover", 25000
        elif c == 3:
            car, rate = "Lamborghini Urus", 35000
        elif c == 4:
            continue
        else:
            print("Invalid choice!")
            continue

        hrs = int(input("Enter hours to rent: "))
        total = rate * hrs
        orders.append([car, rate, hrs, total])
        print(f"{car} added! Total: ₹{total}")

    # Hatchback section
    elif choice == 3:
        print('''Hatchbacks:
1. Swift - ₹5000/hr
2. i20 - ₹6000/hr
3. Mini Cooper - ₹12000/hr
4. Back''')
        c = int(input("Choose car: "))
        if c == 1:
            car, rate = "Swift", 5000
        elif c == 2:
            car, rate = "i20", 6000
        elif c == 3:
            car, rate = "Mini Cooper", 12000
        elif c == 4:
            continue
        else:
            print("Invalid choice!")
            continue

        hrs = int(input("Enter hours to rent: "))
        total = rate * hrs
        orders.append([car, rate, hrs, total])
        print(f"{car} added! Total: ₹{total}")

    # Bill section (ends program here)
    elif choice == 4:
        if not orders:
            print("No cars rented yet!")
            break

        customer = input("\nEnter Customer Name: ")

        print("\n===== RENTAL BILL =====")
        print(f"Customer: {customer}")
        grand_total = 0
        for o in orders:
            print(f"{o[0]} | Rate/hr: ₹{o[1]} | Hours: {o[2]} | Total: ₹{o[3]}")
            grand_total += o[3]

        print("----------------------------")
        print(f"Total Payable Amount: ₹{grand_total}")

        # ---- Payment Section ----
        print('''\nSelect Payment Method:
1. Cash
2. Card
3. UPI''')
        pay = int(input("Enter your payment choice: "))

        if pay == 1:
            print("Payment Successful (Cash Received).")
        elif pay == 2:
            print("Payment Successful (Card Transaction Completed).")
        elif pay == 3:
            print("Payment Successful (UPI Transaction Completed).")
        else:
            print("Invalid option, assuming Cash Payment.")

        print("============================")
        print("Thank you for using our Car Rental Service!\nHave a great day!")
        break  # Exit after showing bill

    elif choice == 5:
        print("Thank you! Visit again.")
        break

    else:
        print("Invalid input! Try again.")
