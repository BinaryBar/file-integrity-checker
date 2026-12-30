# File Integrity Checker

A beginner-friendly Python cybersecurity project that monitors file integrity using the SHA-256 hashing algorithm.

## About the Project

The File Integrity Checker calculates a SHA-256 hash of a file and compares it with a previously saved baseline hash.

If the file content changes, the program detects the modification and displays a warning.

## Features

- SHA-256 hash calculation
- Create and save a trusted baseline
- Detect file modifications
- Simple interactive menu
- Basic error handling

## Project Structure

```text
FileIntegrityChecker/
│
├── file_checker.py
├── sample.txt
├── baseline.txt
└── README.md
```

## Requirements

- Python 3
- No external libraries required

## How to Run

Open PowerShell inside the project folder and run:

```bash
python file_checker.py
```

## Menu Options

1. Create baseline
2. Check file integrity
3. Exit

## Learning Objectives

- Understand file integrity monitoring
- Learn SHA-256 hashing
- Understand baseline comparison
- Practice Python functions and file handling
- Explore a basic cybersecurity defensive technique

## Important Security Note

This is a beginner learning project. In a real security environment, the baseline should be stored securely and separately. If an attacker can modify both the monitored file and its baseline, they may bypass detection.

## Author

Built by Sushmoy

GitHub: [BinaryBar](https://github.com/BinaryBar)