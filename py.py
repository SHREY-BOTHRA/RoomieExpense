print("=== WELCOME TO ROOMIE-EXPENSE ===")

# 1. Input names of 3 friends (Aapke project group ke members ke naam bhi ho sakte hain)
friend1 = input("Enter name of Friend 1: ")
friend2 = input("Enter name of Friend 2: ")
friend3 = input("Enter name of Friend 3: ")

print("\n--- Bill Details ---")
# 2. Input bill details
who_paid = input("Who paid the bill? (Type name exactly): ")
total_bill = float(input("Enter total bill amount (in Rs.): "))

# 3. Basic Math Calculation (Total divided by 3 people)
each_share = total_bill / 3

print("\n=== FINAL SETTLEMENT SUMMARY ===")
print("Total Bill was: Rs.", total_bill)
print("Each person's share is: Rs.", each_share)
print("---------------------------------")

# 4. Simple if-else logic to print who owes whom
if who_paid == friend1:
    print(friend2, "owes Rs.", each_share, "to", friend1)
    print(friend3, "owes Rs.", each_share, "to", friend1)

elif who_paid == friend2:
    print(friend1, "owes Rs.", each_share, "to", friend2)
    print(friend3, "owes Rs.", each_share, "to", friend2)

elif who_paid == friend3:
    print(friend1, "owes Rs.", each_share, "to", friend3)
    print(friend2, "owes Rs.", each_share, "to", friend3)

else:
    print("Invalid name entered! Please run again and type the exact name.")