
# Student Marks Analysis

# Creating lists
names = ["Asha", "Ravi", "Priya", "Rahul", "Sneha",
         "Kiran", "Anu", "Vijay", "Meena", "Arjun"]

marks = [85, 92, 78, 65, 95, 72, 88, 56, 90, 80]

# Finding highest and lowest marks
highest = max(marks)
lowest = min(marks)

# Finding topper and lowest scorer
topper_index = marks.index(highest)
lowest_index = marks.index(lowest)

topper = names[topper_index]
lowest_scorer = names[lowest_index]

# Calculating class average
average = sum(marks) / len(marks)

# Counting students above average
above_average = 0

for mark in marks:
    if mark > average:
        above_average += 1

# Displaying results
print("Student Names:", names)
print("Student Marks:", marks)
print("Topper:", topper, "-", highest)
print("Lowest Scorer:", lowest_scorer, "-", lowest)
print("Class Average:", average)
print("Students Above Average:", above_average)


OUTPUT:
Student Names: ['Asha', 'Ravi', 'Priya', 'Rahul', 'Sneha',
'Kiran', 'Anu', 'Vijay', 'Meena', 'Arjun']

Student Marks: [85, 92, 78, 65, 95, 72, 88, 56, 90, 80]

Topper: Sneha - 95
Lowest Scorer: Vijay - 56
Class Average: 80.1
Students Above Average: 5