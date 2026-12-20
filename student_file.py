name = input("Enter student name: ")
marks = input("Enter student marks: ")

file = open("student_data.txt", "w")

file.write("Student Name: " + name + "\n")
file.write("Marks: " + marks)

file.close()

file = open("student_data.txt", "r")

data = file.read()

print("\nSaved Student Data:")
print(data)

file.close()