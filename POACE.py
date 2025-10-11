import sys
import subprocess
import os
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QLabel, QWidget, QVBoxLayout,
    QMessageBox
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QAction, QActionGroup, QPixmap, QIcon


class ProjectBushnell(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowIcon(QIcon(r"C:\Users\ryand\Documents\POACE\POACE.png"))
        self.setWindowTitle("POACE")
        self.setGeometry(100, 100, 1280, 960)

        self.input_mode = "Mouse"
        self.current_game = None

        self.help_texts = {
            "Atari Home Pong": "Atari Home Pong Controls\n\nEsc is Quit\nSpace is RESET\nLShift is Switch Control Type",
            "Atari Super Pong": "Atari Super Pong Controls\n\nEsc is Quit\nSpace is RESET\nNUM1–NUM4 for game selection\nLShift is Switch Control Type",
            "Coleco Telstar": "Coleco Telstar Controls\n\nEsc is Quit\nSpace is RESET\nLShift is Switch Control Type\n1–3 for difficulty selection",
            "Nintendo Color TV-Game 6": "Nintendo Color TV-Game 6 Controls\n\nEsc is Quit\nSpace is RESET\n1–4 for mode\nLShift is Switch Control Type",
            "Nintendo Color TV-Game 15": "Nintendo Color TV-Game 15 Controls\n\nEsc is Quit\nSpace is RESET\n1–8 for mode\nLShift is Switch Control Type",
        }

        # --- UI SETUP ---
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        central_widget.setLayout(layout)
        central_widget.setStyleSheet("background-color: black;")

        self.image_label = QLabel()
        self.pixmap = QPixmap(r"C:\Users\ryand\Documents\POACE\POACE Logo.png")
        self.image_label.setPixmap(
            self.pixmap.scaled(
                1200, 880,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation
            )
        )
        self.image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.image_label)

        self.init_menu_bar()

    def init_menu_bar(self):
        menubar = self.menuBar()

        # --- Game Menu ---
        game_menu = menubar.addMenu("Game")
        self.game_titles = [
            "Atari Home Pong",
            "Atari Super Pong",
            "Coleco Telstar",
            "Nintendo Color TV-Game 6",
            "Nintendo Color TV-Game 15"
        ]

        for title in self.game_titles:
            action = QAction(title, self)
            action.triggered.connect(lambda checked, t=title: self.load_game(t))
            game_menu.addAction(action)

        game_menu.addSeparator()
        exit_action = QAction("Exit", self)
        exit_action.triggered.connect(self.close)
        game_menu.addAction(exit_action)

        # --- Options Menu ---
        options_menu = menubar.addMenu("Options")
        input_menu = options_menu.addMenu("Input Mode")

        input_group = QActionGroup(self)
        input_group.setExclusive(True)

        self.mouse_action = QAction("Mouse", self, checkable=True)
        self.keyboard_action = QAction("Keyboard", self, checkable=True)
        self.joystick_action = QAction("Joystick", self, checkable=True)
        self.mouse_action.setChecked(True)

        input_group.addAction(self.mouse_action)
        input_group.addAction(self.keyboard_action)
        input_group.addAction(self.joystick_action)

        input_menu.addAction(self.mouse_action)
        input_menu.addAction(self.keyboard_action)
        input_menu.addAction(self.joystick_action)

        # Connect actions
        self.mouse_action.triggered.connect(lambda: self.set_input_mode("Mouse"))
        self.keyboard_action.triggered.connect(lambda: self.set_input_mode("Keyboard"))
        self.joystick_action.triggered.connect(lambda: self.set_input_mode("Joystick"))

        # --- Help Menu ---
        help_menu = menubar.addMenu("Help")
        help_action = QAction("Help", self)
        help_action.triggered.connect(self.show_help)
        help_menu.addAction(help_action)

        # --- About Menu ---
        about_menu = menubar.addMenu("About")
        about_action = QAction("About POACE", self)
        about_action.triggered.connect(self.show_about)
        about_menu.addAction(about_action)

    def set_input_mode(self, mode):
        self.input_mode = mode
        QMessageBox.information(self, "Input Mode Changed", f"Input set to {mode}")
        if self.current_game:
            self.load_game_variant(self.current_game, mode)

    def load_game_variant(self, game_title, mode):
        """Load a version of the selected game based on input mode."""

        base_dir = os.path.join(r"C:\Users\ryand\Documents\POACE", game_title)

        # Handle exceptions for TV-Game file names
        special_filenames = {
            "Nintendo Color TV-Game 6": "Color TV-Game 6",
            "Nintendo Color TV-Game 15": "Color TV-Game 15"
        }

        # Determine base file name
        if game_title in special_filenames:
            base_name = special_filenames[game_title]
        else:
            base_name = game_title

        # Add suffix based on input type
        suffix = ""
        if mode == "Keyboard":
            suffix = "K"
        elif mode == "Joystick":
            suffix = "J"

        filename = f"{base_name}{suffix}.py"
        file_path = os.path.join(base_dir, filename)

        if os.path.exists(file_path):
            self.launch_game(file_path)
        else:
            QMessageBox.warning(self, "Error", f"File not found for {mode} mode:\n{file_path}")

    def launch_game(self, file_path):
        self.hide()
        subprocess.Popen([sys.executable, file_path], cwd=os.path.dirname(file_path))
        self.show()

    def load_game(self, game_title):
        self.current_game = game_title
        self.load_game_variant(game_title, self.input_mode)

    def show_help(self):
        if self.current_game and self.current_game in self.help_texts:
            QMessageBox.information(self, "Help", self.help_texts[self.current_game])
        else:
            QMessageBox.information(self, "Help", "Select a game to view its controls.")

    def show_about(self):
        about_box = QMessageBox(self)
        about_box.setWindowTitle("About")
        about_box.setText(
            "POACE\nVersion 1.0\nCreated by Tommy_SVK and Modified by Ryan Devan\n© 2021–2025"
        )
        about_box.setIconPixmap(QPixmap(r"C:\Users\ryand\Documents\POACE\POACE.png").scaled(64, 64))
        about_box.exec()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ProjectBushnell()
    window.show()
    sys.exit(app.exec())
