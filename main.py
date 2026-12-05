def showOptions() -> None:
    print("Options:")
    print("1 - Insert line")
    print("2 - Save lines")
    print("0 - Exit")
    return None

def saveLines(lines: list) -> None:
    filename = input("Insert filename: ")
    with open(filename, "w", encoding="UTF-8") as file:
        for line in lines:
            file.write(line + "\n")
    return None

def main() -> None:
    print("Program starting.")
    lines = []
    try:
        while True:
            showOptions()
            choice = input("Your choice: ")
            if choice == "1":
                text = input("Insert text: ")
                lines.append(text)
            elif choice == "2":
                saveLines(lines)
            elif choice == "0":
                break
            else:
                print("Unknown option!")
                print()
    except KeyboardInterrupt:
        if len(lines) > 0:
            print("Keyboard interrupt and unsaved progress!")
            choice = input("Save before quit(y/n)?: ")
            if choice.lower() == "y":
                saveLines(lines)
        else:
            print("Closing suddenly.")
    print("Program ending.")
    return None

if __name__ == "__main__":
    main()
