# The Number Guessing Game

```
  / _ \_   _  ___  ___ ___  /__   \ |__   ___    /\ \ \_   _ _ __ ___ | |__   ___ _ __ 
 / /_\/ | | |/ _ \/ __/ __|   / /\/ '_ \ / _ \  /  \/ / | | | '_ ` _ \| '_ \ / _ \ '__|
/ /_\\| |_| |  __/\__ \__ \  / /  | | | |  __/ / /\  /| |_| | | | | | | |_) |  __/ |   
\____/ \__,_|\___||___/___/  \/   |_| |_|\___| \_\ \/  \__,_|_| |_| |_|_.__/ \___|_| 
```

A command-line number guessing game made with Python. The computer picks a random number between 1 and 100 and you have to guess it before you run out of attempts. After every wrong guess the game tells you if your guess was too high or too low.

## Difficulty Levels

- Easy: 10 attempts
- Hard: 5 attempts

## Requirements

Python 3.6 or newer. No extra libraries are needed, the game only uses the built-in `random` module.

## How to Run

```
git clone https://github.com/aboodhasanain/The_Number_Guessing_Game.git
cd The_Number_Guessing_Game
python main.py
```

## How to Play

1. Type `easy` or `hard` to choose the difficulty.
2. Enter a number between 1 and 100.
3. The game tells you if your guess is too high or too low.
4. Keep guessing until you find the number or run out of attempts.

## Files

- `main.py` - the game logic (difficulty selection, guessing loop and hints)
- `art.py` - the ASCII art logo shown at the start of the game
