val1 = int(input("enter the value of val1: "))
val2 = int(input("enter the value of val2: "))

print("before swapping val1=", val1, "val2=", val2)

val1, val2 = val2, val1

print("after swapping val1=", val1, "val2=", val2)