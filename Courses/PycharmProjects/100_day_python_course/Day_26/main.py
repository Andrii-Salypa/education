# name = "Angela"
# letter_list = [letter for letter in name]
# print(letter_list)
#
# doubled_nums = [number*2 for number in range(1,5)]
# print(doubled_nums)
#
# # names = ["Alex", "Beth", "Caroline", "Dave", "Eleanor", "Freddie"]
# # short_names = [name for name in names if len(name) <= 4]
# # print(short_names)
#
import random
names = ["Alex", "Beth", "Caroline", "Dave", "Eleanor", "Freddie"]
# upper_names = [name.upper() for name in names if len(name) >= 5]
# print(upper_names)

student_score = {student:random.randint(1, 100) for student in names}
print(student_score)

passed_students = {student:score for (student, score) in student_score.items() if score >= 60}
#passed_students = {student:student_score[student] for student in student_score if student_score[student] >= 60}
print(passed_students)