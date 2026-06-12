# 🏦 Bank Management System

A console-based Bank Management System built in Python that lets users manage bank accounts with basic banking operations. All data is stored locally using a `data.json` file.

---

## Features

| Option | Feature |
|---|---|
| 1 | Create Account |
| 2 | Deposit Money |
| 3 | Withdraw Money |
| 4 | View Account Details |
| 5 | Update Personal Details |
| 6 | Delete Account |

---

## Tech Stack

- **Language**: Python 3
- **Storage**: JSON (`data.json`)
- **Libraries**: `json`, `random`, `string`, `pathlib`

---

## Getting Started

**Prerequisites:** Python 3.x
No external libraries required.

---

## How It Works

- Accounts are verified using your **Account Number + 4-digit PIN**
- Account numbers are auto-generated in the format `IND000XXXXXX`
- You must be **18+** to create an account
- Deposit limit is capped at **₹1,00,000** per transaction

---

## Project Structure

```
Bank-Management-System/
├── main.py        # Main application
├── data.json      # Auto-generated database
└── README.md      # Documentation
```

---

## ⚠️ Note

PINs are stored as plain text. This project is for **educational purposes only** and is not intended for production use.

---

