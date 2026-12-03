# Assignment 1 - Question 15
marks = []
for i in range(1, 6):
    marks.append(float(input(f"Enter marks for subject {i}: ")))
total = sum(marks)
average = total / 5
print("Total marks =", total)
print("Average marks =", average)
