# Task.
# Calculate shipping charges based on Delivery Zone (1: Local, 2: National, 3: International) and
# Package Tier ('S': Standard, 'E': Express, 'O': Overnight).

Zone = int(input("Enter delivery zone (1. Local, 2. National, 3. International): "))
Tier = input("Enter package tier ('S' Standard, 'E' Express, 'O' Overnight): ").strip().upper()

match Zone:
    case 1:
        match Tier:
            case 'S':
                print("Shipping Charge: ₹50")
            case 'E':
                print("Shipping Charge: ₹150")
            case 'O':
                print("Shipping Charge: ₹350")
            case _:
                print("Invalid Package Tier.")

    case 2:
        match Tier:
            case 'S':
                print("Shipping Charge: ₹200")
            case 'E':
                print("Shipping Charge: ₹400")
            case 'O':
                print("Shipping Charge: ₹650")
            case _:
                print("Invalid Package Tier.")

    case 3:
        match Tier:
            case 'S':
                print("Shipping Charge: ₹2000")
            case 'E':
                print("Shipping Charge: ₹4000")
            case 'O':
                print("Overnight shipping is not available for International zones.")
            case _:
                print("Invalid Package Tier.")

    case _:
        print("Invalid Delivery Zone.")
          