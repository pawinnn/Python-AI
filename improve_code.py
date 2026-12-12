"""age = int(input("Enter your age: "))

if age >= 18:
    print("Eligible")
else:
    print("Not eligible")
"""

# ปรับปรุงโปรแกรมให้รองรับกรณีที่ผู้ใช้กรอกตัวอักษร ค่าว่าง หรืออายุติดลบ


try:
    age = int(input("Enter your age: "))

    if age < 0:
        print("Age cannot be negative.")
    elif age >= 18:
        print("Eligible")
    else:
        print("Not eligible")

except ValueError:
    print("Invalid input. Please enter a valid integer.")