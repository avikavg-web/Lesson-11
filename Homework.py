number = int(input("Give a number: "))

temp = number
count = 0

if temp == 0:
    count = 1
else:
    while temp > 0:
        temp = temp // 10
        count = count + 1

print("the number has ", count)