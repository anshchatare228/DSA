# digits in a number
number = 5873111214
count = 0

while number > 0:
    last_digit = number % 10
    if last_digit > 0:
        count+=1
    number = number // 10

print(count)