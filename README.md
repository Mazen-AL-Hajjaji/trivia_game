# Python Trivia Game

A simple command-line trivia game that tests your knowledge of Python programming concepts.

## Description

This is a fun and educational trivia game that presents random Python-related questions to test your programming knowledge. The game features 12 different questions about Python syntax, data types, operators, and built-in functions.

## Features

- **Random Question Selection**: Each game randomly selects 8 questions from a pool of 12 Python-related questions
- **Score Tracking**: Keeps track of your correct answers and displays your final score
- **Case-Insensitive Answers**: Accepts answers regardless of case (e.g., "DEF", "def", or "Def" all work)
- **Immediate Feedback**: Shows whether your answer is correct or displays the correct answer if wrong
- **Clean Interface**: Simple command-line interface that's easy to use

## Questions Covered

The game includes questions about:
- Python function definitions
- Data types (strings, lists)
- Comments and syntax
- Mathematical operators and precedence
- Built-in functions
- Class definitions
- File extensions
- List methods
- Exception handling
- Module imports

## How to Play

1. **Run the Game**: Execute the Python script
   ```bash
   python trivia_game.py
   ```

2. **Answer Questions**: For each question, type your answer and press Enter
   - Answers are case-insensitive
   - Extra spaces are automatically removed

3. **See Your Score**: After answering all 8 questions, the game displays your final score

## Requirements

- Python 3.x (tested with Python 3.6+)
- No additional dependencies required

## Installation

1. Clone or download this repository
2. Navigate to the project directory
3. Run the game:
   ```bash
   python trivia_game.py
   ```

## Example Gameplay

```
Q1. What is the keyword to define a function in Python?
Your answer: def
Correct!

Q2. What data type is used to store text in Python?
Your answer: string
Wrong. The correct answer is: str

...

Game over! Your final score is 6 out of 8
```

## Customization

You can easily modify the game by:
- Adding more questions to the `questions` dictionary
- Changing the number of questions per game by modifying `total_questions`
- Adding different categories of questions
- Implementing a difficulty system

## Contributing

Feel free to contribute by:
- Adding more Python-related questions
- Improving the user interface
- Adding new features like multiple choice options
- Creating different difficulty levels

## License

This project is open source and available under the MIT License.

## Author

Created as a learning project to practice Python programming concepts.

---

**Have fun learning Python! 🐍**
