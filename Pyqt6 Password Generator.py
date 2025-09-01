"""
Advanced PyQt6 Password Generator
Features:
- PyQt6 UI with light/dark theme toggle
- Animated strength bar (QProgressBar + QPropertyAnimation)
- Auto-regenerate on settings change (real-time)
- Password visibility toggle
- Clipboard integration (pyperclip)
- Secure generation using secrets
- Exclude-character option

PyQt6 installed:pip install PyQt6 pyperclip

"""
import sys
import string
import secrets
import random
import pyperclip
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QCheckBox, QLineEdit, QSlider, QMessageBox, QGroupBox, QFormLayout, QProgressBar
)
from PyQt6.QtCore import Qt, QTimer, QPropertyAnimation

class PasswordGenerator(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Advanced Password Generator (PyQt6)")
        self.setFixedSize(520, 380)
        self.dark_mode = False
        self.init_ui()
        # Generate an initial password
        self.generate_password()

    def init_ui(self):
        main = QVBoxLayout()

        # --- Length control ---
        length_group = QGroupBox("Password Length")
        length_layout = QVBoxLayout()
        self.length_slider = QSlider(Qt.Orientation.Horizontal)
        self.length_slider.setMinimum(8)
        self.length_slider.setMaximum(64)
        self.length_slider.setValue(16)
        self.length_slider.setTickInterval(1)
        self.length_label = QLabel(f"Length: {self.length_slider.value()}")
        self.length_slider.valueChanged.connect(self._on_length_change)
        length_layout.addWidget(self.length_label)
        length_layout.addWidget(self.length_slider)
        length_group.setLayout(length_layout)
        main.addWidget(length_group)

        # --- Character type options ---
        options_group = QGroupBox("Include Characters")
        options_layout = QHBoxLayout()
        self.letters_cb = QCheckBox("Letters (A-Z, a-z)")
        self.letters_cb.setChecked(True)
        self.digits_cb = QCheckBox("Digits (0-9)")
        self.digits_cb.setChecked(True)
        self.symbols_cb = QCheckBox("Symbols (!@#$...)")
        self.symbols_cb.setChecked(True)
        options_layout.addWidget(self.letters_cb)
        options_layout.addWidget(self.digits_cb)
        options_layout.addWidget(self.symbols_cb)
        options_group.setLayout(options_layout)
        main.addWidget(options_group)

        # --- Advanced options: exclude chars ---
        adv_group = QGroupBox("Advanced Options")
        adv_layout = QFormLayout()
        self.exclude_entry = QLineEdit()
        adv_layout.addRow("Exclude characters:", self.exclude_entry)
        adv_group.setLayout(adv_layout)
        main.addWidget(adv_group)

        # --- Password display and actions ---
        pwd_row = QHBoxLayout()
        self.result_entry = QLineEdit()
        self.result_entry.setReadOnly(True)
        self.result_entry.setEchoMode(QLineEdit.EchoMode.Password)  # hidden by default
        self.result_entry.setMinimumWidth(320)
        pwd_row.addWidget(self.result_entry)

        self.toggle_btn = QPushButton("Show")
        self.toggle_btn.clicked.connect(self.toggle_password_visibility)
        pwd_row.addWidget(self.toggle_btn)

        self.copy_btn = QPushButton("Copy")
        self.copy_btn.clicked.connect(self.copy_to_clipboard)
        pwd_row.addWidget(self.copy_btn)

        main.addLayout(pwd_row)

        # --- Strength display (label + animated progress bar) ---
        strength_row = QHBoxLayout()
        self.strength_label = QLabel("Strength: ")
        self.strength_label.setStyleSheet("font-weight: bold;")
        strength_row.addWidget(self.strength_label)

        self.strength_bar = QProgressBar()
        self.strength_bar.setRange(0, 100)
        self.strength_bar.setValue(0)
        self.strength_bar.setTextVisible(False)
        self.strength_bar.setFixedHeight(14)
        strength_row.addWidget(self.strength_bar)

        main.addLayout(strength_row)

        # --- Controls row: generate & theme toggle ---
        controls = QHBoxLayout()
        self.generate_btn = QPushButton("Generate Password")
        self.generate_btn.clicked.connect(self.generate_password)
        controls.addWidget(self.generate_btn)

        self.theme_btn = QPushButton("Dark Mode")
        self.theme_btn.setCheckable(True)
        self.theme_btn.toggled.connect(self.toggle_theme)
        controls.addWidget(self.theme_btn)

        main.addLayout(controls)

        # --- Wire auto-regenerate on changes (real-time) ---
        widgets_to_watch = [
            self.length_slider, self.letters_cb, self.digits_cb,
            self.symbols_cb, self.exclude_entry
        ]
        # Connect signals
        self.length_slider.valueChanged.connect(self.generate_password)
        self.letters_cb.stateChanged.connect(self.generate_password)
        self.digits_cb.stateChanged.connect(self.generate_password)
        self.symbols_cb.stateChanged.connect(self.generate_password)
        self.exclude_entry.textChanged.connect(self.generate_password)

        # Setup animation helper
        self.anim = QPropertyAnimation(self.strength_bar, b"value")
        self.anim.setDuration(450)

        self.setLayout(main)

    def _on_length_change(self, val):
        self.length_label.setText(f"Length: {val}")

    def evaluate_strength(self, password):
        # Basic scoring: length + category coverage
        length = len(password)
        categories = sum([
            any(c.islower() for c in password),
            any(c.isupper() for c in password),
            any(c.isdigit() for c in password),
            any(c in string.punctuation for c in password)
        ])

        score = 0
        # length contribution (0-60)
        if length >= 4:
            score += min(60, (length / 64) * 60)
        # categories contribution (0-40)
        score += (categories / 4) * 40

        # Normalize to 0-100
        score = int(max(0, min(100, score)))

        # Map to label & color
        if score >= 75:
            label, color = "Strong", "#1aa260"
        elif score >= 45:
            label, color = "Medium", "#e68a00"
        else:
            label, color = "Weak", "#c62828"
        return score, label, color

    def generate_password(self):
        length = int(self.length_slider.value())
        use_letters = self.letters_cb.isChecked()
        use_digits = self.digits_cb.isChecked()
        use_symbols = self.symbols_cb.isChecked()
        exclude_chars = self.exclude_entry.text()

        char_pool = ""
        if use_letters:
            char_pool += string.ascii_letters
        if use_digits:
            char_pool += string.digits
        if use_symbols:
            char_pool += string.punctuation

        # Remove excluded characters
        if exclude_chars:
            char_pool = ''.join(ch for ch in char_pool if ch not in exclude_chars)

        if not char_pool:
            # Do not pop messagebox on every auto-regenerate. Only show if user pressed Generate.
            # We'll still set entry blank and strength to Weak.
            self.result_entry.setText("")
            self._animate_strength(0, "Weak", "#c62828")
            return

        # Ensure at least one char from each selected category
        password_chars = []
        if use_letters:
            password_chars.append(secrets.choice(string.ascii_letters))
        if use_digits:
            password_chars.append(secrets.choice(string.digits))
        if use_symbols:
            password_chars.append(secrets.choice(string.punctuation))

        # Fill remainder from pool
        while len(password_chars) < length:
            password_chars.append(secrets.choice(char_pool))

        # Secure shuffle
        random.SystemRandom().shuffle(password_chars)
        password = ''.join(password_chars[:length])

        self.result_entry.setText(password)

        # Evaluate and animate strength
        score, label, color = self.evaluate_strength(password)
        self._animate_strength(score, label, color)

    def _animate_strength(self, score, label, color):
        # Animate progress bar value
        self.anim.stop()
        self.anim.setStartValue(self.strength_bar.value())
        self.anim.setEndValue(score)
        self.anim.start()

        # Update label text and color
        self.strength_label.setText(f"Strength: {label}")
        self.strength_label.setStyleSheet(f"font-weight: bold; color: {color};")

        # Also color the progress bar using stylesheet (subtle)
        # We update stylesheet instantly (no animation for color)
        bar_style = (
            "QProgressBar{border: 1px solid #ccc; border-radius: 7px; background: #eee;}"
            "QProgressBar::chunk{background: %s; border-radius: 7px;}"
        ) % color
        self.strength_bar.setStyleSheet(bar_style)

    def toggle_password_visibility(self):
        if self.result_entry.echoMode() == QLineEdit.EchoMode.Password:
            self.result_entry.setEchoMode(QLineEdit.EchoMode.Normal)
            self.toggle_btn.setText("Hide")
        else:
            self.result_entry.setEchoMode(QLineEdit.EchoMode.Password)
            self.toggle_btn.setText("Show")

    def copy_to_clipboard(self):
        password = self.result_entry.text()
        if not password:
            QMessageBox.warning(self, "Warning", "No password to copy!")
            return
        pyperclip.copy(password)
        self.copy_btn.setText("Copied!")
        self.copy_btn.setStyleSheet("background-color: #b6f5c3;")
        QTimer.singleShot(1300, lambda: (self.copy_btn.setText("Copy"), self.copy_btn.setStyleSheet("")))

    def toggle_theme(self, checked: bool):
        # checked == True => dark mode
        self.dark_mode = checked
        if self.dark_mode:
            self.theme_btn.setText("Light Mode")
            self._apply_dark_theme()
        else:
            self.theme_btn.setText("Dark Mode")
            self._apply_light_theme()

    def _apply_dark_theme(self):
        dark_css = """
        QWidget { background: #121212; color: #e0e0e0; }
        QLineEdit { background: #1e1e1e; color: #e0e0e0; border: 1px solid #333; }
        QPushButton { background: #2a2a2a; color: #e0e0e0; border: 1px solid #333; padding: 6px; }
        QSlider::groove:horizontal { height: 6px; background: #333; }
        QSlider::handle:horizontal { width: 14px; background: #555; }
        QProgressBar { background: #222; }
        """
        self.setStyleSheet(dark_css)

    def _apply_light_theme(self):
        self.setStyleSheet("")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PasswordGenerator()
    window.show()
    sys.exit(app.exec())