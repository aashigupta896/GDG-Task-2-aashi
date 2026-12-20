try:
    file = open("data.txt", "r")
    content = file.read()
    file.close()

    if content.strip() == "":
        print("The file is empty.")
    else:
        print("File Content:")
        print(content)

except FileNotFoundError:
    print("Error: File not found.")