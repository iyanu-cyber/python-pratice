def text_editor():
    print("=== Simple Text Editor ===")

    filename = input("Enter file name to open or create: ")

    try:
        with open(filename, "r") as file:
            content = file.read()

        print("\n--- Existing File Content ---")
        print(content)

    except FileNotFoundError:

        print("\nFile not found. A new file will be created.")
        content = ""

    print("\nType your text below.")
    print("Enter SAVE to save the file.")
    print("Enter EXIT to quit without saving.\n")

    lines = []

    while True:
        line = input("> ")

        if line.strip().upper() == "SAVE":
            with open(filename, "w") as file:

                file.write("\n".join(lines))
            print(f"\nFile '{filename}' saved successfully.")
            break

        elif line.strip().upper() == "EXIT":
            print("\nExiting without saving.")
            break

        else:
            lines.append(line)


text_editor()
