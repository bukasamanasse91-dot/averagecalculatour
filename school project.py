("This is a grade calculator for students.")

print("I will ask you for your grades in four subjects which is Math, English , Science , and history then calculate your average and tell you if you passed or failed.")

print("Pass is any average of 50% or above, and any average below 50% is a fail.")

name = input("What is your Name? ")
while name == "":
    print("Please enter your name.")
    name = input("What is your Name? ")

print("Enter your grades in the following subjects: Math, English, Science, and History")

math_grade = float(input("Math: "))
while math_grade < 0 or math_grade > 100:
    print("Please enter a valid grade between 0 and 100.")
    math_grade = float(input("Math: "))

english_grade = float(input("English: "))
while english_grade < 0 or english_grade > 100:
    print("Please enter a valid grade between 0 and 100.")
    english_grade = float(input("English: "))

science_grade = float(input("Science: "))
while science_grade < 0 or science_grade > 100:
    print("Please enter a valid grade between 0 and 100.")
    science_grade = float(input("Science: "))

history_grade = float(input("History: "))
while history_grade < 0 or history_grade > 100:
    print("Please enter a valid grade between 0 and 100.")
    history_grade = float(input("History: "))

average = (math_grade + english_grade + science_grade + history_grade) / 4
print(f"\nYour average is: {average:.2f}%")


if average >= 80:
    grade = "A"
elif average >= 70:
    grade = "B"
elif average >= 60:
    grade = "C"
elif average >= 50:
    grade = "D"
else:
    grade = "F"
print(f"Letter Grade: {grade}")

if average >= 80:
    remark = "Excellent!"
elif average >= 70:
    remark = "Very Good!"
elif average >= 50:
    remark = "Good."
else:
    remark = "Needs Improvement."

print(remark)
if average >= 50:
    print(f"Congratulations, {name}! You passed with an average of {average:.2f}%.")
else:
    print(f"Sorry, {name}. You have failed with an average of {average:.2f}%.")

print("Thank you for using the grade calculator. See you next time!")