print("\nWelcome to the Pattern Generator and Number Analyzer!" )

menu = '''
Select an option:
            1. Generate a Pattern
            2. Analyze a Range of numbers
            3. Exit
'''

while True:
    print(menu)

    choice = int(input("Enter your choice: "))

    if choice == 1:
        rows = int(input("Enter the number of rows for the pattern: "))

        print("Pattern:")
        for i in range(1,rows+1):
            print("*"*i)

    elif choice == 2:
        start = int(input("\nEnter the start of the range: "))
        end = int(input("Enter the end of the range: "))
        print("")

        for i in range(start,end+1): 
            if i%2:
              print(f"The number  {i} is even")
            else:
             print(f"The number  {i} is odd")

        total = sum(range(start,end+1))

        print(f"\nSum of all numbers from {start} to {end} is: {total}")

    elif choice == 3:
        print("\nExiting the program. Goodbye!")
        break
    else:
        print("Invalid input please enter between 1 to 3")
