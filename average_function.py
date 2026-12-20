def calculate_average(marks):
    total = sum(marks)
    average = total / len(marks)
    return average


marks = []

for i in range(5):
    mark = float(input("Enter marks: "))
    marks.append(mark)

result = calculate_average(marks)

print("Average Marks:", result)