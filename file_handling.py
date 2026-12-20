file = open("sample.txt", "w")

file.write("Hello! I am learning Python file handling.")

file.close()


file = open("sample.txt", "r")

content = file.read()

print("File Content:", content)

file.close()