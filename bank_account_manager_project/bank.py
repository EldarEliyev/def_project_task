def manage_account(balance: int, transaction_type: str, amount: float):
    if transaction_type == "deposit":
        result_deposit = amount + balance 
        return result_deposit
    elif transaction_type == "withdraw":
        if amount <= balance:
            result_withdraw = balance  - amount
            return result_withdraw
        else:
            return "No negative balance."
        

print(manage_account(1000, "deposit", 200))
print(manage_account(1200, "withdraw", 500))
print(manage_account(700, "withdraw", 1000))
print(manage_account(500, "deposit", 150))
print(manage_account(650, "withdraw", 650))
