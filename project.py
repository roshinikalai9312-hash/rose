# print("BEAUTY PARLOUR")

# services = {
#     1: ("Haircut", 150),
#     2: ("Hair Spa", 500),
#     3: ("Facial", 700),
#     4: ("Eyebrow Threading", 50),
#     5: ("Manicure", 300),
#     6: ("Pedicure", 350),
#     7: ("Full Body Waxing", 1000)
# }

# total_bill = 0
# selected_services = []

# while True:
#     print("\n---- SERVICE MENU ----")
#     for key, value in services.items():
#         print(f"{key}. {value[0]} - ₹{value[1]}")

#     choice = input("\nDo you want to add a service? (yes/no): ").lower()

#     if choice == "no":
#         break

#     service_no = int(input("Enter service number: "))

#     if service_no in services:
#         service_name, price = services[service_no]
#         selected_services.append((service_name, price))
#         total_bill += price
#         print(f"Added: {service_name} - ₹{price}")
#     else:
#         print("Invalid service number!")

# # Discount rule
# discount = 0
# if total_bill > 1000:
#     discount = total_bill * 0.10  # 10% discount

# final_amount = total_bill - discount

# # Print the bill
# print("\n====== FINAL BILL ======")
# for name, price in selected_services:
#     print(f"{name} - ₹{price}")

# print("------------------------")
# print(f"Total Amount: ₹{total_bill}")
# print(f"Discount: ₹{discount}")
# print(f"Final Amount to Pay: ₹{final_amount}")
# print("Thank you! Visit Again...")


# import pandas as pd

print("===== BEAUTY PARLOUR =====")

services = {
    1: ("Haircut", 150),
    2: ("Hair Spa", 500),
    3: ("Facial", 700),
    4: ("Eyebrow Threading", 50),
    5: ("Manicure", 300),
    6: ("Pedicure", 350),
    7: ("Full Body Waxing", 1000)
}
haircut_types = {
    1: "U-Cut",
    2: "V-Cut",
    3: "Feather Cut"
}

total_bill = 0
selected_services = []

while True:
    print("\n---- SERVICE MENU ----")
    for key, value in services.items():
        print(f"{key}. {value[0]} - ₹{value[1]}")

    choice = input("\nDo you want to add a service? (yes/no): ").lower()
    if choice == "no":
        break

    mode = input("Add a single service or multiple services? (single/multiple): ").lower()

    if mode == "single":
        service_no = int(input("Enter service number: "))
        if service_no in services:
            service_name, price = services[service_no]
            if service_name == "Haircut":
                print("\nChoose Haircut type:")
                for key, type_name in haircut_types.items():
                    print(f"{key}. {type_name}")
                type_choice = int(input("Enter type number: "))
                if type_choice in haircut_types:
                    service_name += f" ({haircut_types[type_choice]})"

            selected_services.append((service_name, price))
            total_bill += price
            print(f"Added: {service_name} - ₹{price}")
        else:
            print("Invalid service number!")

    elif mode == "multiple":
        service_input = input("Enter service numbers separated by commas: ")
        service_numbers = service_input.split(',')
        for s in service_numbers:
            service_no = int(s.strip())
            if service_no in services:
                service_name, price = services[service_no]
                if service_name == "Haircut":
                    print("\nChoose Haircut type:")
                    for key, type_name in haircut_types.items():
                        print(f"{key}. {type_name}")
                    type_choice = int(input("Enter type number: "))
                    if type_choice in haircut_types:
                        service_name += f" ({haircut_types[type_choice]})"
                selected_services.append((service_name, price))
                total_bill += price
                print(f"Added: {service_name} - ₹{price}")
            else:
                print(f"Invalid service number: {service_no}")
    else:
        print("Invalid mode! Please type 'single' or 'multiple'.")

# Discount rule
discount = 0
if total_bill > 1000:
    discount = total_bill * 0.10

final_amount = total_bill - discount
# Print the bill
print("\n====== FINAL BILL ======")
for name, price in selected_services:
    print(f"{name} - ₹{price}")

print("------------------------")
print(f"Total Amount: ₹{total_bill}")
print(f"Discount: ₹{discount}")
print(f"Final Amount to Pay: ₹{final_amount}")
print("Thank you! Visit Again...")

review = input("\nPlease give your review of our service (1-5 stars): ")
print(f"Thank you for your review: {review} ")