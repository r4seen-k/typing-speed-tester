# Typing Speed Checker

## What it is

A command-line typing speed tester written in Python. Type a randomly generated
passage at one of three difficulty levels, then see your raw WPM, net WPM, and
accuracy. Runs are saved locally so you can review your history and stats.

## Requirements

- Python 3.9 or later.
- Windows Command Prompt (`cmd.exe`).
- The `windows-curses` package for the typing interface.
- The `wonderwords` package for generating practice words.

## Run the application

### Run from source

1. Clone the repository, open Command Prompt, and change to the project folder:

   ```cmd
   cd /d C:\path\to\typing-speed-tester
   ```

2. (Optional) Create and activate a virtual environment:

   ```cmd
   py -m venv .venv
   .venv\Scripts\activate.bat
   ```

3. Install the dependencies:

   ```cmd
   py -m pip install wonderwords windows-curses
   ```

4. Start the tester:

   ```cmd
   py main.py
   ```

### Use a packaged executable

1. Download the executable
2. In Command Prompt, change to the directory with the executable and run:

```cmd
"Typing Speed Checker.exe"
```

## How to use it

At the prompt, enter one of these commands:

- `wpm` — start a test. Choose `easy`, `medium`, or `hard`, then enter a word
  count (up to 40).
- `history` — list saved runs, including their IDs, word counts, WPM, accuracy,
  and difficulty.
- `stats` — view overall stats or stats for `easy`, `medium`, or `hard`.
- `del` — delete a saved run by its ID.
- `clear` — clear all saved runs.
- `exit` — close the application.

The test starts when you type the first character. Your results are saved in
`SpeedCheckDb.sqlite` in the current working directory.

## Motivation

I wanted to practice Python and get hands-on with measuring typing speed, and also work more granularly with the terminal. The
project also gave me a way to save results and compare my performance over time. Also my friend was bragging about his 200 wpm on monkeytype, so I was like "I can make something like that for one of my terra projects."

## FYI

Use command prompt instead of powershell because for some reason powershell shifts the viewport so the line you are typing on is at the top (thus hiding the line with the sentence you are copying)
