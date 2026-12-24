# Program Fee Installment Calculator

name = input("Enter your name: ")
months = int(input("Enter your installment plan (months): "))

fee = 5000

if months > 0:
    installment = fee / months

    print("\nHi,", name)
    print(f"Total program fee: RM{fee:,.2f}")
    print(f"Monthly installment: RM{installment:,.2f}")
    print("Please pay on time.")
    print("Thank you!")
else:
    print("Invalid installment period.")
