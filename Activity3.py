number = int(input("Give me a number: "))
x = 0
temp = number

while temp > 0:
    digit = temp % 10
    x += digit**3
    temp //= 10

if number == x:
    print("It's and armstrong number")
else:
    print("It's not an armstrong number")