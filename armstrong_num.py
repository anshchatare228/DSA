# armstrong number
num = 16345
og = num
total = 0

power = len(str(num))

while num > 0:
    last_digit = num % 10
    if last_digit > 0:
        new = last_digit ** power
        total += new
    num = num // 10

if total == og:
    print("the given number is an armstrong number")
else:
    print("the given number is not an armstrong number")
