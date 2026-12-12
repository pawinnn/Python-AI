def add(a, b):
    return a + b


assert add(5, 3) == 8
assert add(0, 0) == 0
assert add(-5, 5) == 0
assert add(-2, -3) == -5

print("All tests passed!")

#โปรแกรมจะตรวจสอบทุก Assertion ตามลำดับ หาก Assertion ใดไม่ผ่าน 
#โปรแกรมจะหยุดที่จุดนั้น เว้นแต่จะมีการจัดการ Exception ไว้