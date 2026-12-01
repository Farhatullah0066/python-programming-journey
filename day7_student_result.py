def calculate_total(maths, python, english):
    total = maths + python + english
    return total

result = calculate_total(95, 88, 92)
print(result)

def calculate_average(maths, python, english):
    total = calculate_total(maths, python, english)
    average = total / 3
    return average

avg = calculate_average(95, 88, 92)
print(avg)

def get_grade(average):
    if average >= 90:
        return 'A'
    elif average >= 80:
        return 'B'
    elif average >= 70:
        return 'C'
    elif average >= 60:
        return 'D'
    else:
        return 'F'

grade = get_grade(avg)
print(get_grade(95))
print(get_grade(88))
print(get_grade(92))



def display_result(name, total, average, grade):
    print("\n----- STUDENT RESULT -----")
    print("Name:", name)
    print("Total:", total)
    print("Average:", round(average, 2))
    print("Grade:", grade)
    
    name = "Ali"

display_result("Ali", result, avg, grade)