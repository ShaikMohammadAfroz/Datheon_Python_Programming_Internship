# Datheon Python Internship Tasks

A collection of four standalone Python command-line utilities built using only the Python standard library.

## Prerequisites

- **Python 3.10 or higher** (uses modern type hints such as `float | None` and `tuple[str, str]`, plus `Path.with_stem`)
- No third-party packages required
- Internet access is optional for **Task 2** (falls back to manual price entry if live lookup fails)

## Project Structure

```text
Datheon/
├── assets/
│   ├── task1_output.png                              # Sample output for Task 1
│   ├── task2_output.png                              # Sample output for Task 2
│   ├── task3_output.png                              # Sample output for Task 3
│   └── task4_output.png                              # Sample output for Task 4
├── Task1/
│   └── hangman.py                                    # Terminal Hangman game
├── Task2/
│   ├── constituents.csv                              # S&P 500 ticker & sector metadata (503 companies)
│   ├── portfolio.py                                  # Stock portfolio tracker & CSV exporter
│   └── portfolio_summary.csv                         # Sample exported portfolio report
├── Task3/
│   └── Automated file organizer & cleanup utility.py # Extension-based file organizer
├── Task4/
│   ├── chatbot.py                                    # Rule-based FAQ support chatbot
│   └── sample_faq.json                               # Greetings and FAQ responses
├── launcher.py                                       # Interactive menu launcher for all tasks
└── README.md
```

## Quick Start

Run any task from the interactive menu launcher at the repository root:

```bash
python launcher.py
```

Each task runs with its own directory as the working directory so local data files (such as `Task2/constituents.csv` and `Task4/sample_faq.json`) resolve automatically.

## Overview

| Task | Script | Description |
| :--- | :--- | :--- |
| **Task 1** | [`Task1/hangman.py`](Task1/hangman.py) | Interactive CLI Hangman game with ASCII art and custom word-list support |
| **Task 2** | [`Task2/portfolio.py`](Task2/portfolio.py) | Stock portfolio tracker with S&P 500 lookup, live prices, and CSV export |
| **Task 3** | [`Task3/Automated file organizer & cleanup utility.py`](Task3/Automated%20file%20organizer%20%26%20cleanup%20utility.py) | Sorts files in a directory into categorized subfolders safely |
| **Task 4** | [`Task4/chatbot.py`](Task4/chatbot.py) | Regex-based CLI FAQ chatbot powered by a JSON knowledge base |

---

## Task 1 — Hangman Game

A classic terminal Hangman game featuring 7 ASCII art stages (6 allowed mistakes).

### Features
- Loads words from an optional `words.txt` in the current working directory (keeps alphabetic lines with at least 5 characters); otherwise uses a built-in list of 10 words (`DEFAULT_WORDS`).
- Validates input to accept only single alphabetic letters.
- Tracks guessed letters with no penalty for repeated guesses.
- Supports replaying immediately after a win or loss.

### Run
```bash
cd Task1
python hangman.py
```

### Sample Output
![Task 1 Hangman Output](assets/task1_output.png)

---

## Task 2 — Stock Portfolio Tracker

An interactive portfolio calculator that validates holdings against S&P 500 metadata, fetches live market prices, prints a summary table, and exports results to CSV.

### Features
- Loads 503 companies (symbol, name, GICS sector) from `constituents.csv` and prompts for confirmation before adding tickers not listed there.
- Automatically computes the weighted average buy price if the same ticker is entered multiple times.
- Fetches current prices from Yahoo Finance's chart API (converting `.` to `-` for class shares, e.g., `BRK.B` → `BRK-B`), with manual price entry as a fallback.
- Prints invested capital, market value, and dollar/percentage gain or loss, and overwrites `portfolio_summary.csv` with the following columns:
  `Timestamp`, `Ticker`, `Security`, `Sector`, `Quantity`, `Buy_Price`, `Current_Price`, `Invested_Capital`, `Market_Value`, `Gain_Loss_Dollar`, `Gain_Loss_Percent`.

### Run
Run the script from inside `Task2` so it locates `constituents.csv` and writes `portfolio_summary.csv` in the same folder:

```bash
cd Task2
python portfolio.py
```

Enter stock ticker symbols along with buy price and share quantity. Type `DONE` when finished to fetch prices and generate the report.

### Sample Output
![Task 2 Stock Portfolio Tracker Output](assets/task2_output.png)

---

## Task 3 — Automated File Organizer

Sorts top-level files in a target directory into category subfolders based on file extension.

### Category Mappings
| Folder | Extensions |
| :--- | :--- |
| `Documents` | `.pdf`, `.docx`, `.doc`, `.txt`, `.xlsx`, `.pptx` |
| `Images` | `.jpg`, `.jpeg`, `.png`, `.gif`, `.svg`, `.webp` |
| `Videos` | `.mp4`, `.mkv`, `.avi`, `.mov` |
| `Archives` | `.zip`, `.rar`, `.tar`, `.gz` |
| `Code` | `.py`, `.c`, `.cpp`, `.js`, `.html`, `.css`, `.json` |

### Features
- Skips subdirectories, itself, and files with unmapped extensions.
- Avoids overwriting existing files by appending numeric suffixes (e.g., `report_1.pdf`).
- Catches `FileExistsError`, `PermissionError`, and `OSError` and reports moved/skipped counts by category.

### Run
By default, running the script organizes `~/Downloads`. To target a different folder, update the argument passed to `organize_directory(...)` at the bottom of the script.

```bash
cd Task3
python "Automated file organizer & cleanup utility.py"
```

### Sample Output
![Task 3 Automated File Organizer Output](assets/task3_output.png)

---

## Task 4 — Rule-Based FAQ Chatbot

A lightweight CLI support assistant that matches user queries against regex intent patterns and replies using `sample_faq.json`.

### Features
- Loads greetings and FAQ entries from `sample_faq.json` relative to the script's location.
- Normalizes input (lowercases and removes punctuation) before matching intents.
- Responds to:
  - **Greetings** (`hello`, `hi`, `hey`, `good morning`, `good afternoon`)
  - **Hours of operation** (`hours`, `open`, `time`, `operation`, `schedule`, `timing`)
  - **Project submission** (`submit`, `upload`, `github`, `repo`, `repository`, `project`)
  - **Certificates** (`certificate`, `cert`, `credential`, `review`)
  - **Exit commands** (`bye`, `exit`, `quit`, `goodbye`, `see ya`)
- Provides a fallback prompt listing supported topics for unrecognized input.

### Run
```bash
cd Task4
python chatbot.py
```

### Sample Output
![Task 4 FAQ Chatbot Output](assets/task4_output.png)

---

## License

This repository is provided for educational and internship portfolio purposes.
