def analyze_result(name, roll, marks):
    total = sum(marks)
    average = total / len(marks)

    # Assign grade
    if average >= 90:
        grade = "A"
    elif average >= 75:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 40:
        grade = "D"
    else:
        grade = "Fail"

    # Display results
    print("\nStudent:", name, "(Roll:", roll, ")")
    print("Total:", total)
    print("Average:", average)
    print("Grade:", grade)

    # Find subjects below 40
    below_40 = []
    for i in range(len(marks)):
        if marks[i] < 40:
            below_40.append("Subject " + str(i + 1))

    if below_40:
        print("Subjects below 40:", ", ".join(below_40))
    else:
        print("No subjects below 40")


# User Input
name = input("Enter student name: ")
roll = int(input("Enter roll number: "))

marks = []
for i in range(5):
    mark = float(input(f"Enter marks for Subject {i+1}: "))
    marks.append(mark)

# Call function
analyze_result(name, roll, marks)