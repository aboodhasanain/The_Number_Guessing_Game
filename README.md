# 🎯 The Number Guessing Game

```
  / _ \_   _  ___  ___ ___  /__   \ |__   ___    /\ \ \_   _ _ __ ___ | |__   ___ _ __ 
 / /_\/ | | |/ _ \/ __/ __|   / /\/ '_ \ / _ \  /  \/ / | | | '_ ` _ \| '_ \ / _ \ '__|
/ /_\\| |_| |  __/\__ \__ \  / /  | | | |  __/ / /\  /| |_| | | | | | | |_) |  __/ |   
\____/ \__,_|\___||___/___/  \/   |_| |_|\___| \_\ \/  \__,_|_| |_| |_|_.__/ \___|_| 
```

A simple command-line game written in Python. The computer picks a random number between **1 and 100**, and you try to guess it before you run out of attempts.

## ✨ Features

- 🎲 A random number between 1 and 100 every game
- 🔼🔽 A "Too high" or "Too low" hint after every wrong guess
- 🧮 Shows how many attempts you have left
- ⚙️ Two difficulty levels:

| Level | Attempts |
|-------|----------|
| Easy  | 10       |
| Hard  | 5        |

## 🚀 Getting Started

### Requirements
- Python 3.6 or newer
- No extra libraries needed (it only uses Python's built-in `random` module)

### Run the game
```bash
git clone https://github.com/aboodhasanain/The_Number_Guessing_Game.git
cd The_Number_Guessing_Game
python main.py
```

## 🎮 How to Play

1. Start the game and choose a difficulty by typing `easy` or `hard`.
2. Type your guess (a whole number from 1 to 100).
3. The game tells you whether your guess is too high or too low.
4. Keep guessing until you find the number or run out of attempts.

## 📁 Project Structure

```
The_Number_Guessing_Game/
├── main.py   # Game logic: difficulty selection, guessing loop, and hints
└── art.py    # ASCII art logo shown when the game starts
```

## 🛠️ Built With

- **Python**: `random`, `while` loops, conditionals, functions, and global variables

## 👤 Author

**aboodhasanain**: [GitHub Profile](https://github.com/aboodhasanain)
