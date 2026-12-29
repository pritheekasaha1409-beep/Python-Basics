# Python-Basics
Five small scripts on Python Fundamentals




## 1. Simple Calculator

A menu-driven calculator that performs addition, subtraction, multiplication, division and factorial.

### How it works

1. Choose an operation from the menu.
2. Enter the number(s). Invalid input shows "Invalid number!".
3. The result is displayed. Division by zero and factorials of negative numbers are not allowed.

The menu repeats until you enter 0.

### Run

`python calculator.py`



## 2. Number Guessing Game

The computer picks a random number from 1 to 100, and you try to guess it.

### How it works

1. Enter your guess.
2. The program says whether it is too high or too low.
3. Keep guessing until you get it right. The number of attempts is then shown.

### Run

`python guessing_game.py`



## 3. To-Do List

A menu-driven to-do list that keeps your tasks between runs.

### Features

- View, add and delete tasks
- Tasks are saved in `tasks.txt`
- Handles invalid input

### Run

`python todo.py`



## 4. Word Frequency Counter

Reads a text file and shows its most frequently used words.

### Features

- Ignores capital letters and punctuation
- Displays the top 10 words with their counts
- Handles a missing file

### Run

`python word_counter.py`



## 5. Marks Analyser

Reads student marks from a CSV file and summarises the results.

### Features

- Shows the average marks
- Shows the highest and lowest scorers
- Skips invalid entries and handles a missing file

### Sample `marks.csv`

    name,marks
    Asha,82
    Ravi,67
    Meena,91

### Run

`python marks_analyser.py`