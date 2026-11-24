import sys
import os
import json

from PyQt5.QtGui import QIcon, QDoubleValidator, QIntValidator
from PyQt5.QtCore import Qt, QUrl, QTimer
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, \
    QPushButton, QLineEdit, QComboBox, QRadioButton, QButtonGroup
from PyQt5.QtMultimedia import QSoundEffect
from pathlib import Path


DATA_FILE = Path.home() / ".cal_census" / "data.json"

# BUTTON CONFIGURATION


class HoverButton(QPushButton):
    def __init__(self, text="", parent=None):
        super().__init__(text, parent)

        self.grow = 20
        self.normal_rect = None

    def enterEvent(self, event):
        if self.normal_rect is None:
            self.normal_rect = self.geometry()
            g = self.grow
            self.setGeometry(self.normal_rect.adjusted(-g // 2, -g // 2, g // 2, g // 2))
        super().enterEvent(event)

    def leaveEvent(self, event):
        if self.normal_rect is not None:
            self.setGeometry(self.normal_rect)
            self.normal_rect = None
        super().leaveEvent(event)

# MAIN WINDOW

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Cal-Census")
        self.setGeometry(300, 250, 2000, 1250)
        self.setStyleSheet("background-color: lightgray;")
        self.setFixedSize(self.size())
        validator = QIntValidator(self)

        self.current_day = None
        self.load_data()

    # LABELS

        # TITLE WIDGET
        self.title = QLabel("Cal-Census", self)

        # OPTIONS WIDGET
        self.option = QLabel("What would you like to do?", self)

        # VIEW LABEL
        self.view_cal = QLabel(self)


    # LINE EDITS

        # DAILY LINE EDIT
        self.daily = QLineEdit(self)
        self.daily.setPlaceholderText("What is your daily calorie goal?")
        self.daily.setValidator(validator)

        # ENTER LINE EDIT

        self.enter_cal = QLineEdit(self)
        self.enter_cal.setPlaceholderText("Enter number of calories")
        self.enter_cal.setValidator(validator)

        # EDIT LINE EDIT

        self.edit_cal = QLineEdit(self)
        self.edit_cal.setPlaceholderText("Edit number of calories")
        self.edit_cal.setValidator(validator)

    # BUTTONS

        # MENU BUTTONS
        self.start = HoverButton("Start", self)

        # DAY BUTTONS
        self.day1 = HoverButton("Monday", self)
        self.day2 = HoverButton("Tuesday", self)
        self.day3 = HoverButton("Wednesday", self)
        self.day4 = HoverButton("Thursday", self)
        self.day5 = HoverButton("Friday", self)
        self.day6 = HoverButton("Saturday", self)
        self.day7 = HoverButton("Sunday", self)

        # AFTER OPTION BUTTONS

        self.enter = HoverButton("Enter", self)
        self.edit = HoverButton("Edit", self)
        self.view = HoverButton("View", self)
        self.save = HoverButton("Save", self)
        self.calories = {}


        # CONTINUE BUTTON
        self.continue_from_daily = HoverButton("Continue", self)

        # BACK BUTTONS



        self.initUI()

    def initUI(self):

    # LABEL CONFIGURATIONS

        # TITLE CONFIGURATION
        self.title.setGeometry(275, 10, 1500, 250)
        self.title.setStyleSheet("background-color: white;"
                                 "border-radius: 40px;"
                                 "font-size: 200px;"
                                 "font-weight: bold;"
                                 "font-family: Comic Sans MS;"
                                 "border-style: solid;"
                                 "border-width: 10px;"
                                 "border-color: black;")
        self.title.setAlignment(Qt.AlignCenter)

        # OPTION CONFIGURATION
        self.option.setGeometry(390, 300, 1250, 100)
        self.option.setStyleSheet("background-color: white;"
                                 "border-radius: 40px;"
                                 "font-size: 60px;"
                                 "font-weight: bold;"
                                 "font-family: Comic Sans MS;"
                                 "border-style: solid;"
                                 "border-width: 7px;"
                                 "border-color: black;")
        self.option.setAlignment(Qt.AlignCenter)
        self.option.hide()

        # VIEW LABEL CONFIGURATION

        self.view_cal.setGeometry(345, 400, 1350, 200)
        self.view_cal.setStyleSheet("background-color: white;"
                                   "border-radius: 20px;"
                                   "font-size: 50px;"
                                   "font-weight: bold;"
                                   "font-family: Comic Sans MS;"
                                   "border-style: solid;"
                                   "border-width: 7px;"
                                   "border-color: black;")
        self.view_cal.setAlignment(Qt.AlignCenter)
        self.view_cal.hide()




    # LINE EDIT CONFIGURATIONS

        # DAILY LINE EDIT CONFIGURATION

        self.daily.setGeometry(275, 400, 1500, 100)
        self.daily.setStyleSheet("""
                   QLineEdit {
                       background-color: white;
                       border-radius: 20px;
                       font-size: 50px;
                       font-weight: bold;
                       font-family: Comic Sans MS;
                       border-style: solid;
                       border-width: 7px;
                       border-color: black;
                   }
                   """)
        self.daily.setAlignment(Qt.AlignCenter)
        self.daily.hide()

        # ENTER LINE EDIT CONFIGURATION

        self.enter_cal.setGeometry(345, 400, 1350, 200)
        self.enter_cal.setStyleSheet("""
                               QLineEdit {
                                   background-color: white;
                                   border-radius: 20px;
                                   font-size: 50px;
                                   font-weight: bold;
                                   font-family: Comic Sans MS;
                                   border-style: solid;
                                   border-width: 7px;
                                   border-color: black;
                               }
                               """)
        self.enter_cal.setAlignment(Qt.AlignCenter)
        self.enter_cal.hide()

        # EDIT LINE EDIT CONFIGURATION

        self.edit_cal.setGeometry(345, 400, 1350, 200)
        self.edit_cal.setStyleSheet("""
                                       QLineEdit {
                                           background-color: white;
                                           border-radius: 20px;
                                           font-size: 50px;
                                           font-weight: bold;
                                           font-family: Comic Sans MS;
                                           border-style: solid;
                                           border-width: 7px;
                                           border-color: black;
                                       }
                                       """)
        self.edit_cal.setAlignment(Qt.AlignCenter)
        self.edit_cal.hide()


    # BUTTON CONFIGURATIONS

        # START BUTTON CONFIGURATION
        self.start.setGeometry(600, 400, 800, 120)
        self.start.setStyleSheet("""
            QPushButton {
                background-color: white;
                border-radius: 20px;
                font-size: 90px;
                font-weight: bold;
                font-family: Comic Sans MS;
                border-style: solid;
                border-width: 7px;
                border-color: black;
            }
            QPushButton:hover {
                background-color: lightgray;
                border-radius: 50px;
                font-size: 100px;
            }
            """)
        self.start.clicked.connect(self.startClicked)

        # CONTINUE_FROM_DAILY BUTTON CONFIGURATION
        self.continue_from_daily.setGeometry(600, 550, 800, 120)
        self.continue_from_daily.setStyleSheet("""
                    QPushButton {
                        background-color: white;
                        border-radius: 20px;
                        font-size: 90px;
                        font-weight: bold;
                        font-family: Comic Sans MS;
                        border-style: solid;
                        border-width: 7px;
                        border-color: black;
                    }
                    QPushButton:hover {
                        background-color: lightgray;
                        border-radius: 50px;
                        font-size: 100px;
                    }
                    """)
        self.continue_from_daily.clicked.connect(self.continue_from_daily_Clicked)
        self.continue_from_daily.hide()

    # AFTER OPTION BUTTONS CONFIGURATION

        # ENTER BUTTON CONFIGURATION
        self.enter.setGeometry(50, 500, 600, 120)
        self.enter.setStyleSheet("""
                            QPushButton {
                                background-color: white;
                                border-radius: 20px;
                                font-size: 35px;
                                font-weight: bold;
                                font-family: Comic Sans MS;
                                border-style: solid;
                                border-width: 7px;
                                border-color: black;
                            }
                            QPushButton:hover {
                                background-color: lightgray;
                                border-radius: 50px;
                                font-size: 40px;
                            }
                            """)
        self.enter.clicked.connect(self.enter_Clicked)
        self.enter.hide()

        # EDIT BUTTON CONFIGURATION
        self.edit.setGeometry(700, 500, 600, 120)
        self.edit.setStyleSheet("""
                                    QPushButton {
                                        background-color: white;
                                        border-radius: 20px;
                                        font-size: 35px;
                                        font-weight: bold;
                                        font-family: Comic Sans MS;
                                        border-style: solid;
                                        border-width: 7px;
                                        border-color: black;
                                    }
                                    QPushButton:hover {
                                        background-color: lightgray;
                                        border-radius: 50px;
                                        font-size: 40px;
                                    }
                                    """)
        self.edit.clicked.connect(self.edit_Clicked)
        self.edit.hide()

        # VIEW BUTTON CONFIGURATION
        self.view.setGeometry(1350, 500, 600, 120)
        self.view.setStyleSheet("""
                                    QPushButton {
                                        background-color: white;
                                        border-radius: 20px;
                                        font-size: 35px;
                                        font-weight: bold;
                                        font-family: Comic Sans MS;
                                        border-style: solid;
                                        border-width: 7px;
                                        border-color: black;
                                    }
                                    QPushButton:hover {
                                        background-color: lightgray;
                                        border-radius: 50px;
                                        font-size: 40px;
                                    }
                                    """)
        self.view.clicked.connect(self.view_Clicked)
        self.view.hide()

        # SAVE BUTTON CONFIGURATION
        self.save.setGeometry(500, 650, 1000, 100)
        self.save.setStyleSheet("""
                                   QPushButton {
                                       background-color: white;
                                       border-radius: 20px;
                                       font-size: 50px;
                                       font-weight: bold;
                                       font-family: Comic Sans MS;
                                       border-style: solid;
                                       border-width: 6px;
                                       border-color: black;
                                   }
                                   QPushButton:hover {
                                        background-color: lightgray;
                                        border-radius: 50px;
                                        font-size: 65px;
                                    }
                                   """)
        self.save.clicked.connect(self.save_Clicked)
        self.save.hide()


    # DAY BUTTONS CONFIGURATION

        # DAY 1
        self.day1.setGeometry(125, 450, 225, 175)
        self.day1.setStyleSheet("""
                            QPushButton {
                                background-color: white;
                                border-radius: 20px;
                                font-size: 35px;
                                font-weight: bold;
                                font-family: Comic Sans MS;
                                border-style: solid;
                                border-width: 7px;
                                border-color: black;
                            }
                            QPushButton:hover {
                                background-color: lightgray;
                                border-radius: 50px;
                                font-size: 45px;
                            }
                            """)
        self.day1.clicked.connect(lambda: self.day_Clicked("Monday"))
        self.day1.hide()


        # DAY 2
        self.day2.setGeometry(375, 450, 225, 175)
        self.day2.setStyleSheet("""
                                    QPushButton {
                                        background-color: white;
                                        border-radius: 20px;
                                        font-size: 35px;
                                        font-weight: bold;
                                        font-family: Comic Sans MS;
                                        border-style: solid;
                                        border-width: 7px;
                                        border-color: black;
                                    }
                                    QPushButton:hover {
                                        background-color: lightgray;
                                        border-radius: 50px;
                                        font-size: 45px;
                                    }
                                    """)
        self.day2.clicked.connect(lambda: self.day_Clicked("Tuesday"))
        self.day2.hide()


        # DAY 3
        self.day3.setGeometry(625, 450, 225, 175)
        self.day3.setStyleSheet("""
                                    QPushButton {
                                        background-color: white;
                                        border-radius: 20px;
                                        font-size: 35px;
                                        font-weight: bold;
                                        font-family: Comic Sans MS;
                                        border-style: solid;
                                        border-width: 7px;
                                        border-color: black;
                                    }
                                    QPushButton:hover {
                                        background-color: lightgray;
                                        border-radius: 50px;
                                        font-size: 40px;
                                    }
                                    """)
        self.day3.clicked.connect(lambda: self.day_Clicked("Wednesday"))
        self.day3.hide()


        # DAY 4
        self.day4.setGeometry(875, 450, 225, 175)
        self.day4.setStyleSheet("""
                                    QPushButton {
                                        background-color: white;
                                        border-radius: 20px;
                                        font-size: 35px;
                                        font-weight: bold;
                                        font-family: Comic Sans MS;
                                        border-style: solid;
                                        border-width: 7px;
                                        border-color: black;
                                    }
                                    QPushButton:hover {
                                        background-color: lightgray;
                                        border-radius: 50px;
                                        font-size: 45px;
                                    }
                                    """)
        self.day4.clicked.connect(lambda: self.day_Clicked("Thursday"))
        self.day4.hide()


        # DAY 5
        self.day5.setGeometry(1125, 450, 225, 175)
        self.day5.setStyleSheet("""
                                    QPushButton {
                                        background-color: white;
                                        border-radius: 20px;
                                        font-size: 35px;
                                        font-weight: bold;
                                        font-family: Comic Sans MS;
                                        border-style: solid;
                                        border-width: 7px;
                                        border-color: black;
                                    }
                                    QPushButton:hover {
                                        background-color: lightgray;
                                        border-radius: 50px;
                                        font-size: 45px;
                                    }
                                    """)
        self.day5.clicked.connect(lambda: self.day_Clicked("Friday"))
        self.day5.hide()


        # DAY 6
        self.day6.setGeometry(1375, 450, 225, 175)
        self.day6.setStyleSheet("""
                                    QPushButton {
                                        background-color: white;
                                        border-radius: 20px;
                                        font-size: 35px;
                                        font-weight: bold;
                                        font-family: Comic Sans MS;
                                        border-style: solid;
                                        border-width: 7px;
                                        border-color: black;
                                    }
                                    QPushButton:hover {
                                        background-color: lightgray;
                                        border-radius: 50px;
                                        font-size: 45px;
                                    }
                                    """)
        self.day6.clicked.connect(lambda: self.day_Clicked("Saturday"))
        self.day6.hide()


        # DAY 7
        self.day7.setGeometry(1625, 450, 225, 175)
        self.day7.setStyleSheet("""
                                    QPushButton {
                                        background-color: white;
                                        border-radius: 20px;
                                        font-size: 35px;
                                        font-weight: bold;
                                        font-family: Comic Sans MS;
                                        border-style: solid;
                                        border-width: 7px;
                                        border-color: black;
                                    }
                                    QPushButton:hover {
                                        background-color: lightgray;
                                        border-radius: 50px;
                                        font-size: 45px;
                                    }
                                    """)
        self.day7.clicked.connect(lambda: self.day_Clicked("Sunday"))
        self.day7.hide()


# BUTTONS

    # START BUTTON

    def startClicked(self):
        # HIDING
        self.start.hide()

        # SHOWING
        self.daily.show()
        self.continue_from_daily.show()

    # CONTINUE BUTTON

    def continue_from_daily_Clicked(self):
        if self.daily.text() != "":
            self.daily.hide()
            self.continue_from_daily.hide()
            self.day1.show()
            self.day2.show()
            self.day3.show()
            self.day4.show()
            self.day5.show()
            self.day6.show()
            self.day7.show()
        else:
            self.daily.setPlaceholderText("Please enter whole number.")


    # DAY BUTTONS

    def day_Clicked(self, day_name):
        for button in (self.day1, self.day2, self.day3, self.day4,
                    self.day5, self.day6, self.day7):
            button.hide()

        for button in (self.option, self.enter, self.edit, self.view):
            button.show()

        self.current_day = day_name
        self.enter.setText(f"Enter calories for {day_name}")
        self.edit.setText(f"Edit calories for {day_name}")
        self.view.setText(f"View calories for {day_name}")

# AFTER OPTION BUTTONS

    # SAVE BUTTON

    def save_Clicked(self):
        text = self.enter_cal.text()

        if text != "":
            self.calories[self.current_day] = int(text)
            self.save_data()
            self.enter_cal.clear()


            self.save.setText("Saved")
            QTimer.singleShot(800, self.after_save)
        else:
            self.save.setText("Please enter whole number.")
            QTimer.singleShot(1000, lambda: self.save.setText("Save"))

    def after_save(self):
        self.save.setText("Save")
        self.enter_cal.hide()
        self.save.hide()

        self.option.show()
        self.enter.show()
        self.edit.show()
        self.view.show()


    # ENTER BUTTON

    def enter_Clicked(self):
        # CHECK
        if self.current_day in self.calories:
            self.enter.setText("Already entered (use Edit)")
            QTimer.singleShot(1500, lambda: self.enter.setText(f"Enter calories for {self.current_day}"))
            return

        # HIDING
        self.enter.hide()
        self.edit.hide()
        self.view.hide()
        self.option.hide()

        # SHOWING
        self.enter_cal.clear()
        self.enter_cal.show()
        self.save.show()




    # EDIT BUTTON

    def edit_Clicked(self):
        # CHECK
        if self.current_day not in self.calories:
            self.edit.setText("Nothing to edit yet")
            QTimer.singleShot(1500, lambda: self.edit.setText(f"Edit calories for {self.current_day}"))
            return

        # HIDING
        self.enter.hide()
        self.edit.hide()
        self.view.hide()
        self.option.hide()

        # SHOWING
        self.enter_cal.setText(str(self.calories[self.current_day]))
        self.enter_cal.show()
        self.save.show()



    # VIEW BUTTON

    def view_Clicked(self):
        # SHOWING
        if self.current_day not in self.calories:
            self.view.setText("Nothing to view yet")
            QTimer.singleShot(1500, lambda: self.view.setText(f"View calories for {self.current_day}"))
            return
        else:
            self.view_cal.show()
            self.view_cal.setText(str(self.calories[self.current_day]))

        # HIDING
        self.enter.hide()
        self.edit.hide()
        self.view.hide()
        self.option.hide()


# SAVE AND LOAD

    def load_data(self):
        try:
            with open(DATA_FILE, "r") as f:
                data = json.load(f)
            self.calories = data.get("calories", {})
            self.daily_goal = data.get("daily_goal", 0)
        except (FileNotFoundError, json.JSONDecodeError):
            self.calories = {}
            self.daily_goal = 0

    def save_data(self):
        DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
        with open(DATA_FILE, "w") as f:
            json.dump({"calories": self.calories, "daily_goal": self.daily_goal}, f)





def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()



