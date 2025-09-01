# 🔑 Advanced PyQt6 Password Generator

A modern, feature-rich desktop password generator built with **Python** and **PyQt6**.  
It provides a clean user interface, real-time password generation, strength analysis, light/dark themes, and clipboard integration.

---

## ✨ Features

- **Interactive PyQt6 UI** — Smooth, responsive, and easy-to-use interface.
- **Light/Dark Theme Toggle** — Switch themes instantly without restarting.
- **Animated Password Strength Bar** — Visual indication with color coding.
- **Real-Time Auto-Regeneration** — Password updates instantly when settings change.
- **Password Visibility Toggle** — Show or hide generated passwords.
- **Clipboard Integration** — One-click copy using `pyperclip`.
- **Secure Password Generation** — Uses Python’s `secrets` module for cryptographic randomness.
- **Exclude Characters Option** — Avoid unwanted symbols or characters.
- **Category Inclusion Control** — Choose between letters, digits, and symbols.
- **Ensures Category Coverage** — At least one character from each selected category is guaranteed.

---

## 📦 Requirements

- **Python** 3.8+
- **PyQt6**
- **pyperclip**

Install dependencies via pip:

pip install PyQt6 pyperclip

🖥 UI Overview
Component	Description
Password Length Slider	Set password length (8–64 characters).
Character Type Checkboxes	Choose to include letters, digits, and/or symbols.
Exclude Characters Field	Enter characters to exclude from the generated password.
Password Display	Shows the generated password (hidden by default).
Show/Hide Button	Toggle password visibility.
Copy Button	Copy password to clipboard.
Strength Bar	Displays password strength (Weak, Medium, Strong) with color.
Generate Button	Manually generate a new password.
Theme Toggle	Switch between dark and light mode.

🔒 Security Notes
Uses secrets.choice() for cryptographically secure password generation.

Ensures at least one character from each selected category.

No passwords are stored — they are only displayed in the UI and optionally copied to the clipboard.

📜 License
This project is licensed under the MIT License.
You are free to use, modify, and distribute this software.

## 🖥 UI Overview

| Component                  | Description |
|----------------------------|-------------|
| **Password Length Slider** | Set password length (8–64 characters). |
| **Character Type Checkboxes** | Choose to include letters, digits, and/or symbols. |
| **Exclude Characters Field** | Enter characters to exclude from the generated password. |
| **Password Display** | Shows the generated password (hidden by default). |
| **Show/Hide Button** | Toggle password visibility. |
| **Copy Button** | Copy password to clipboard. |
| **Strength Bar** | Displays password strength (*Weak*, *Medium*, *Strong*) with color. |
| **Generate Button** | Manually generate a new password. |
| **Theme Toggle** | Switch between dark and light mode. |

---

## 🔒 Security Notes
- Uses `secrets.choice()` for cryptographically secure password generation.
- Ensures at least one character from each selected category.
- No passwords are stored — they are only displayed in the UI and optionally copied to the clipboard.

---

## 📜 License
This project is licensed under the **MIT License**.  
You are free to use, modify, and distribute this software.

Author : Diksha Nagavekar