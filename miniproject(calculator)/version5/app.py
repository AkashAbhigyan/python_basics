import arithmetic
import unit_converter
import geometry_calculator

while True:
    print("===== Simple Calculator =====")
    print()
    print("1. Arithmetic Calculator")
    print("2. Simple Converter")
    print("3. Area Calculator")
    print("4. Quit")

    try:
        choice = int(input("Enter your choice (1-4): "))
        print()

        if choice == 4:
            print("Thank you for using the calculator!")
            break

        elif choice == 1:
            arithmetic.menu()
            
        elif choice == 2:
            unit_converter.menu()

        elif choice == 3:
            geometry_calculator.menu()

        else:
            print("Error: Invalid choice. Please select a valid option.")
            continue

    except ValueError:
        print("Please enter a valid number.")
        continue
