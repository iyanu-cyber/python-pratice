def text_editor():
    filename = input("Enter file name to open or create: ")
    try:
        with open(filename, "r")as file:
            content = file.read()
            print(content)
    except FileNotFoundError:
        print("File not found. A new file will be created.")
        content = ""
