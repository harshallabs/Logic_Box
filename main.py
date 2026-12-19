print("\nWelcome to the Pattern Generator and Number Analyzer!\n" )

menu = '''
Select an option:
1. Generate a Pattern
2. Analyze a Range of numbers
3. Exit
'''

while True:
    print(menu)

    choice = int(input("Enter your choice: "))

    if choice ==1:
        rows = int(input("Enter the number of rows for the pattern: "))
    elif choice == 2:
        start = int(input("Enter the start of the range: "))
        end = int(input("Enter the end of the range: "))

    elif choice == 3:
        print("\nExiting the program. Goodbye!")
        break
    else:
        print("Invalid input please enter between 1 to 3")
