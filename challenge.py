numbers = []
even = []
odd = []
divisible = []

for i in range(1,101):
    numbers.append(i)
print("numbers =",numbers)

for i in numbers:
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)
print("even number =",even)
print("odd number =",odd)

for i in numbers:
    if i % 3 == 0 and i % 5 == 0:
        divisible.append(i)
print("divisible =",divisible)




