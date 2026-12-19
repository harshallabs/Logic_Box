# Logic Box: Pattern Generator and Number Analyzer

A menu-driven Python console application that generates patterns using nested loops and analyzes a range of numbers using control statements.

## Overview

This project demonstrates core Python control-flow concepts:

- `for` and `while` loops
- Nested loops
- The `range()` function
- Control statements: `break`, `continue`, `pass`
- Input validation and error handling
- Menu-driven program design

## Features

### Pattern Generator
- Generates a **right-angled triangle** pattern
- Accepts the number of rows from the user
- Uses nested loops to control rows and columns

### Number Analyzer
- Accepts a start and end number from the user
- Uses `range()` to iterate over the given range
- Displays whether each number is **odd or even**
- Calculates and displays the **sum of all numbers** in the range

### General
- Menu-driven interface with an exit option
- Input validation with clear error messages and re-prompting
- Welcome and exit messages

## Requirements

- Python 3.8 or higher

No external libraries are required.

## Installation

```bash
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>
```

## Usage

```bash
python main.py
```

## Output
![Program Output](Output.png)

## Program Flow

1. **Welcome**: displays a greeting and the available features.
2. **Menu**: the user selects Pattern Generation, Number Analysis, or Exit.
3. **Pattern Generation**: validates the row count and prints the pattern using nested loops.
4. **Number Analysis**: validates the range, labels each number odd or even, and prints the sum.
5. **Exit**: ends the program with a goodbye message.

## Input Validation

- Menu choice must be 1, 2, or 3.
- Number of rows must be a positive integer.
- End of range must be greater than the start of the range.
- Invalid input displays an error message and prompts the user again.

## Project Structure

```text
.
├── main.py
├── Output.png       
└── README.md     
```

## Assumptions

- Only the right-angled triangle pattern is implemented, as specified in the requirements.
- The range is inclusive of both the start and end numbers.
- Inputs are whole numbers; non-numeric input is rejected with an error message.
- The program runs in a loop until the user chooses Exit.

## Author

**Harshal**

