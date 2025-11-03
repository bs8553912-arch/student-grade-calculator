# Student Grade Calculator
# Author: Bharti
# Description: Calculates total marks, average, percentage, and grade for a student.

def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "Fail"

def main():
    print("🎓 Student Grade Calculator 🎓")
    print("-" * 35)
    subjects = ["Maths", "Science", "English", "Computer", "Social Studies"]
    marks = []
    for subject in subjects:
        score = float(input(f"Enter marks in {subject}: "))
        marks.append(score)
    total = sum(marks)
    average = total / len(subjects)
    percentage = (total / 500) * 100
    grade = calculate_grade(percentage)
    print("\n📊 Result Summary 📊")
    print(f"Total Marks: {total}/500")
    print(f"Average Marks: {average:.2f}")
    print(f"Percentage: {percentage:.2f}%")
    print(f"Grade: {grade}")

if __name__ == "__main__":
    main()
