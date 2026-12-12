def calculate_final_price(amount):
    if amount < 0:
        raise ValueError("Invalid amount")

    if amount >= 1000:
        return round(amount * 0.9, 2)

    return amount

assert calculate_final_price(500) == 500
assert calculate_final_price(1500) == 1350
assert calculate_final_price(999) == 999
assert calculate_final_price(1000) == 900
assert calculate_final_price(1001) == 900.90
assert calculate_final_price(0) == 0

print("All valid amount tests passed!")



try:
    calculate_final_price(-100)

except ValueError:
    print("Negative amount test passed!")

else:
    raise AssertionError(
        "Expected ValueError for negative amount"
    )