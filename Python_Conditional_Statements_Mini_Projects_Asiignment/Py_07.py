# Mobile Data Plan Bill

customer_name = input("Enter customer name: ")
plan_type = input("Enter plan type (Basic/Standard/Premium): ").strip().lower()
extra_data_used = float(input("Enter extra data used in GB: "))

if extra_data_used < 0:
    print("Invalid data usage. Data usage cannot be negative.")
else:
    if plan_type == "basic":
        base_charge = 299
        included_data = 10
    elif plan_type == "standard":
        base_charge = 499
        included_data = 25
    elif plan_type == "premium":
        base_charge = 799
        included_data = 50
    else:
        base_charge = -1
        included_data = 0

    if base_charge == -1:
        print("Invalid plan type. Choose Basic, Standard, or Premium.")
    else:
        extra_data = extra_data_used
        extra_data_charge = extra_data * 20

        if extra_data > 10:
            surcharge = 100
        else:
            surcharge = 0

        final_bill = base_charge + extra_data_charge + surcharge

        print("\nCustomer Name:", customer_name)
        print("Plan Type:", plan_type.title())
        print("Base Plan Charge: Rs.", base_charge)
        print("Extra Data Used Beyond Plan:", extra_data, "GB")
        print("Extra Data Charge: Rs.", extra_data_charge)
        print("Surcharge: Rs.", surcharge)
        print("Final Bill: Rs.", final_bill)
