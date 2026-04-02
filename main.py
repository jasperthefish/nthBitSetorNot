# Write a program to check if the nth bit is set or not.

num = int(input("Enter an integer: "))
n = int(input("Enter the position of the bit you want to check is set: "))
# count = 0
# temp = n

# for i in range(0, temp+1):
#     temp >>= 1
# if temp&1 == 1:
#         count = count + 1

# if count == 1:
#     print(f"The bit is set")
# else:
#     print(f"The bit is not set")


if num & (1 << (n - 1)):
    print("The position bit is set.")
else:
    print("The bit is not set.")