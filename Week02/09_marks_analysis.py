marks = [78, 65, 92, 85, 48, 91]

passing_marks = []
failing_marks = []

# A for loop is appropriate because we need to check every mark in the list.
for mark in marks:
    if mark >= 50:
        passing_marks.append(mark)
    else:
        failing_marks.append(mark)

# Calculate the average without using a statistics library.
total = 0

for mark in marks:
    total += mark

average = total / len(marks)

highest = max(marks)
lowest = min(marks)

print("Passing marks:", passing_marks)
print("Failing marks:", failing_marks)
print("Class average:", round(average, 2))
print("Highest mark:", highest)
print("Lowest mark:", lowest)