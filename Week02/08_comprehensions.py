values = []
for number in range(1, 6):
 values.append(number ** 2)

print(values)

values_comp = [number ** 2 for number in range(1, 6)]


print(values_comp)

# E2. Even and odd values
even = [number for number in range(1, 51) if number % 2 == 0]
odd = [number for number in range(1, 51) if number % 2 != 0]

print("Even:", even)
print("Odd:", odd)

