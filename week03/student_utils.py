def calculate_average(marks):
    return sum(marks) / len(marks)


def calculate_grade(average):
    if average >= 85:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


def format_summary(name, average, grade):
    return f"Student: {name}, Average: {average:.2f}, Grade: {grade}"
