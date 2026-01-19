# Input total bill amount
bill_amount = float(input("Enter total bill amount: "))

# Input amount paid by customer
paid_amount = float(input("Enter amount paid by customer: "))

# Calculate due amount
due_amount = bill_amount - paid_amount

# Display result
if due_amount > 0:
    print("Customer due amount is:", due_amount)
elif due_amount == 0:
    print("No due amount. Bill is fully paid.")
else:
    print("Extra amount paid:", abs(due_amount))
