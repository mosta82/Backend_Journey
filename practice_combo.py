# students = [
#     {"name": "Arafat", "score": 85},
#     {"name": "Nadia", "score": 90},
#     {"name": "Rashed", "score": 75},
# ]


# def get_total_score(student_list):
#     total = 0
#     for student in student_list:
#         total += student["score"]
#     return total


# total_score = get_total_score(students)
# print("Total score:", total_score)


# Student information
students = [
    {"name": "Rahim", "score": 80},
    {"name": "Karim", "score": 90},
    {"name": "Hasan", "score": 70}
]


# Function to calculate total score
def get_total_score(students):
    total = 0

    for student in students:
        total += student["score"]

    return total


# Function to calculate average score
def get_average_score(student_list, total):
    if len(student_list) == 0:
        return 0

    return total / len(student_list)


# Calculate total and average
total = get_total_score(students)
average = get_average_score(students, total)


# Print results
print("Student List:")

for student in students:
    print(student["name"], "-", student["score"])

print("Total Score:", total)
print("Average Score:", average)
