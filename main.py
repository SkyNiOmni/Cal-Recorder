import sys
import json
import re

from PyQt5.QtGui import QIcon, QIntValidator
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, \
    QPushButton, QLineEdit, QListWidget, QMessageBox, QInputDialog, QWidget

from pathlib import Path

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday",
        "Friday", "Saturday", "Sunday"]

DESIGN_W, DESIGN_H = 2000, 1250

BTN_STYLE = """
    QPushButton {
        background-color: white; border-radius: 20px; font-size: 50px;
        font-weight: bold; font-family: Comic Sans MS;
        border-style: solid; border-width: 7px; border-color: black;
    }
    QPushButton:hover { background-color: lightgray; border-radius: 50px; 
                        font-size: 65px;}
"""

DATA_FILE = Path.home() / ".cal_recorder" / "data.json"

BASE_DIR = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))
LOGO_FILE = BASE_DIR / "Assets" / "Images" / "logo.png"


# BUTTON CONFIGURATION


class HoverButton(QPushButton):
    def __init__(self, text="", parent=None):
        super().__init__(text, parent)
        self.setFocusPolicy(Qt.NoFocus)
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

    def hideEvent(self, event):
        if self.normal_rect is not None:
            self.setGeometry(self.normal_rect)
            self.normal_rect = None
        super().hideEvent(event)

# MAIN WINDOW

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Cal-Recorder")
        self.setWindowIcon(QIcon(str(LOGO_FILE)))
        screen = QApplication.primaryScreen().availableGeometry()
        self.ui_scale = min(screen.width() / DESIGN_W,
                            screen.height() / DESIGN_H, 1.0) * 0.95
        w = int(DESIGN_W * self.ui_scale)
        h = int(DESIGN_H * self.ui_scale)
        self.setGeometry(screen.x() + (screen.width() - w) // 2,
                         screen.y() + (screen.height() - h) // 2, w, h)
        self.setStyleSheet("background-color: lightgray;")
        self.setFixedSize(w, h)
        validator = QIntValidator(0, 99999, self)

        self.screen = "start"
        self.current_day = None
        self.load_data()

    # LABELS

        # TITLE WIDGET
        self.title = QLabel("Cal-Recorder", self)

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

    # BUTTONS

        # MENU BUTTONS
        self.start = HoverButton("Start", self)

        # BACK BUTTON
        self.back = HoverButton("Go Back", self)

        # MAIN MENU BUTTON
        self.menu = HoverButton("Main Menu", self)

        # DAY BUTTONS
        self.day1 = HoverButton("Monday", self)
        self.day2 = HoverButton("Tuesday", self)
        self.day3 = HoverButton("Wednesday", self)
        self.day4 = HoverButton("Thursday", self)
        self.day5 = HoverButton("Friday", self)
        self.day6 = HoverButton("Saturday", self)
        self.day7 = HoverButton("Sunday", self)

        # WEEK BUTTONS

        self.weeks_btn = HoverButton("Saved Weeks", self)
        self.save_week_btn = HoverButton("Save This Week", self)
        self.confirm_week = HoverButton("Save Week", self)
        self.view_week = HoverButton("View", self)
        self.delete_week = HoverButton("Delete", self)
        self.week_name = QLineEdit(self)
        self.week_list = QListWidget(self)
        self.week_view = QLabel(self)

        # SETTINGS

        self.settings_btn = HoverButton("Settings", self)
        self.change_goal_btn = HoverButton("Change Goal", self)
        self.wipe_btn = HoverButton("Wipe This Week", self)
        self.goal_edit = QLineEdit(self)
        self.goal_edit.setPlaceholderText("New daily calorie goal")
        self.goal_edit.setValidator(validator)
        self.save_goal = HoverButton("Save Goal", self)
        self.save_goal_wipe = HoverButton("Save + Wipe Week", self)
        self.rename_week = HoverButton("Rename", self)

        # AFTER OPTION BUTTONS

        self.enter = HoverButton("Enter", self)
        self.edit = HoverButton("Edit", self)
        self.view = HoverButton("View", self)
        self.save = HoverButton("Save", self)


        # CONTINUE BUTTON
        self.continue_from_daily = HoverButton("Continue", self)

        self.initUI()
        self.apply_scale()
        self.menu_Clicked()

        # HIDE ALL FUNCTION

    def hide_all(self):
        for w in (self.start, self.daily, self.continue_from_daily,
                  self.day1, self.day2, self.day3, self.day4,
                  self.day5, self.day6, self.day7,
                  self.option, self.enter, self.edit, self.view,
                  self.enter_cal, self.view_cal, self.save,
                  self.back, self.menu, self.weeks_btn,
                  self.save_week_btn, self.confirm_week,
                  self.view_week, self.delete_week, self.week_name,
                  self.week_list, self.week_view, self.settings_btn,
                  self.change_goal_btn, self.wipe_btn, self.goal_edit,
                  self.save_goal, self.save_goal_wipe, self.rename_week):
            w.hide()

    def initUI(self):

    # LABEL CONFIGURATIONS

        # TITLE CONFIGURATION
        self.title.setGeometry(275, 10, 1500, 250)
        self.title.setStyleSheet("background-color: white;"
                                 "border-radius: 40px;"
                                 "font-size: 175px;"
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

        # BACK BUTTON CONFIGURATION

        self.back.setGeometry(600, 800, 800, 120)
        self.back.setStyleSheet("""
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
        self.back.clicked.connect(self.back_Clicked)

        # MAIN MENU BUTTON CONFIGURATION

        self.menu.setGeometry(600, 1000, 800, 120)
        self.menu.setStyleSheet("""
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
        self.menu.clicked.connect(self.menu_Clicked)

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

    # SAVE WEEK BUTTONS CONFIGURATION

        self.weeks_btn.setGeometry(600, 550, 800, 120)
        self.weeks_btn.setStyleSheet(BTN_STYLE)
        self.weeks_btn.clicked.connect(self.weeks_Clicked)

        self.save_week_btn.setGeometry(500, 680, 1000, 100)
        self.save_week_btn.setStyleSheet(BTN_STYLE)
        self.save_week_btn.clicked.connect(self.save_week_Clicked)

        self.confirm_week.setGeometry(500, 650, 1000, 100)
        self.confirm_week.setStyleSheet(BTN_STYLE)
        self.confirm_week.clicked.connect(self.confirm_week_Clicked)

        self.view_week.setGeometry(345, 650, 430, 100)
        self.view_week.setStyleSheet(BTN_STYLE)
        self.view_week.clicked.connect(self.view_week_Clicked)

        self.rename_week.setGeometry(805, 650, 430, 100)
        self.rename_week.setStyleSheet(BTN_STYLE)
        self.rename_week.clicked.connect(self.rename_week_Clicked)

        self.delete_week.setGeometry(1265, 650, 430, 100)
        self.delete_week.setStyleSheet(BTN_STYLE)
        self.delete_week.clicked.connect(self.delete_week_Clicked)

        self.week_name.setGeometry(345, 400, 1350, 120)
        self.week_name.setStyleSheet("""
                QLineEdit { background-color: white; border-radius: 20px;
                    font-size: 50px; font-weight: bold; font-family: Comic Sans MS;
                    border-style: solid; border-width: 7px; border-color: black; }
            """)
        self.week_name.setAlignment(Qt.AlignCenter)

        self.week_list.setGeometry(345, 290, 1350, 340)
        self.week_list.setStyleSheet("""
                QListWidget { background-color: white; border-radius: 20px;
                    font-size: 40px; font-weight: bold; font-family: Comic Sans MS;
                    border: 7px solid black; }
                QListWidget::item:selected { background-color: lightgray; color: black; }
            """)

        self.week_view.setGeometry(345, 290, 1350, 490)
        self.week_view.setStyleSheet("""
                background-color: white; border-radius: 20px; font-size: 36px;
                font-weight: bold; font-family: Comic Sans MS;
                border-style: solid; border-width: 7px; border-color: black;
            """)
        self.week_view.setAlignment(Qt.AlignCenter)

    # SETTINGS CONFIGURATION

        self.settings_btn.setGeometry(600, 700, 800, 120)
        self.settings_btn.setStyleSheet(BTN_STYLE)
        self.settings_btn.clicked.connect(self.show_settings)

        self.change_goal_btn.setGeometry(600, 450, 800, 120)
        self.change_goal_btn.setStyleSheet(BTN_STYLE)
        self.change_goal_btn.clicked.connect(self.change_goal_Clicked)

        self.wipe_btn.setGeometry(600, 600, 800, 120)
        self.wipe_btn.setStyleSheet(BTN_STYLE)
        self.wipe_btn.clicked.connect(self.wipe_Clicked)

        self.goal_edit.setGeometry(345, 400, 1350, 120)
        self.goal_edit.setStyleSheet("""
            QLineEdit { background-color: white; border-radius: 20px;
                font-size: 50px; font-weight: bold; font-family: Comic Sans MS;
                border-style: solid; border-width: 7px; border-color: black; }
        """)
        self.goal_edit.setAlignment(Qt.AlignCenter)

        self.save_goal.setGeometry(345, 570, 650, 100)
        self.save_goal.setStyleSheet(BTN_STYLE)
        self.save_goal.clicked.connect(lambda: self.apply_goal(False))

        self.save_goal_wipe.setGeometry(1045, 570, 650, 100)
        self.save_goal_wipe.setStyleSheet(BTN_STYLE)
        self.save_goal_wipe.clicked.connect(lambda: self.apply_goal(True))

# WINDOW

    def apply_scale(self):
        f = self.ui_scale
        if f >= 0.999:
            return

        def px(match):
            return f"{max(1, round(int(match.group(1)) * f))}px"

        for w in self.findChildren(QWidget, options=Qt.FindDirectChildrenOnly):
            if not isinstance(w, (QLabel, QPushButton, QLineEdit, QListWidget)):
                continue
            g = w.geometry()
            w.setGeometry(round(g.x() * f), round(g.y() * f),
                          round(g.width() * f), round(g.height() * f))
            css = w.styleSheet()
            if css:
                w.setStyleSheet(re.sub(r"(\d+)px", px, css))
            if isinstance(w, HoverButton):
                w.grow = round(w.grow * f)

# HANDLING

    def show_days(self):
        self.hide_all()
        for d in (self.day1, self.day2, self.day3, self.day4,
                  self.day5, self.day6, self.day7):
            d.show()
        if len(self.calories) == 7:
            self.save_week_btn.show()
        self.back.show()
        self.screen = "days"

    def show_options(self):
        self.hide_all()
        for w in (self.option, self.enter, self.edit, self.view,
                  self.back, self.menu):
            w.show()
        self.screen = "options"

# BUTTONS

    # START BUTTON

    def startClicked(self):
        if self.daily_goal:
            self.show_days()
        else:
            self.hide_all()
            self.daily.show()
            self.continue_from_daily.show()
            self.screen = "daily"

    # BACK BUTTON

    def back_Clicked(self):
        if self.screen in ("entry", "view"):
            self.enter_cal.clear()
            self.show_options()
        elif self.screen in ("options", "weekname"):
            self.show_days()
        elif self.screen == "weekview":
            self.show_weeks()
        elif self.screen == "goal":
            self.show_settings()
        else:
            self.menu_Clicked()



    # MAIN MENU BUTTON

    def menu_Clicked(self):
        self.hide_all()
        self.start.show()
        self.weeks_btn.show()
        self.settings_btn.show()
        self.screen = "start"


    # CONTINUE BUTTON

    def continue_from_daily_Clicked(self):
        text = self.daily.text()
        if text.isdigit() and int(text) > 0:
            self.daily_goal = int(text)
            self.save_data()
            self.show_days()
        else:
            self.daily.clear()
            self.daily.setPlaceholderText("Please enter a whole number above 0.")


    # DAY BUTTONS

    def day_Clicked(self, day_name):
        self.current_day = day_name
        self.enter.setText(f"Enter calories for {day_name}")
        self.edit.setText(f"Edit calories for {day_name}")
        self.view.setText(f"View calories for {day_name}")
        self.show_options()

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
        if self.screen == "entry":
            self.show_options()


    # ENTER BUTTON

    def enter_Clicked(self):
        # CHECK
        if self.current_day in self.calories:
            self.enter.setText("Already entered (use Edit)")
            QTimer.singleShot(1500, lambda: self.enter.setText(f"Enter calories for {self.current_day}"))
            return

        self.hide_all()
        self.enter_cal.clear()
        self.enter_cal.show()
        self.save.show()
        self.back.show()
        self.menu.show()
        self.screen = "entry"


    # EDIT BUTTON

    def edit_Clicked(self):
        # CHECK
        if self.current_day not in self.calories:
            self.edit.setText("Nothing to edit yet")
            QTimer.singleShot(1500, lambda: self.edit.setText(f"Edit calories for {self.current_day}"))
            return

        self.hide_all()
        self.enter_cal.setText(str(self.calories[self.current_day]))
        self.enter_cal.show()
        self.save.show()
        self.back.show()
        self.menu.show()
        self.screen = "entry"



    # VIEW BUTTON

    def view_Clicked(self):
        # SHOWING
        if self.current_day not in self.calories:
            self.view.setText("Nothing to view yet")
            QTimer.singleShot(1500, lambda: self.view.setText(f"View calories for {self.current_day}"))
            return

        self.hide_all()
        self.view_cal.setText(str(self.calories[self.current_day]))
        self.view_cal.show()
        self.back.show()
        self.menu.show()
        self.screen = "view"


# SAVE AND LOAD

    def load_data(self):
        try:
            with open(DATA_FILE, "r") as f:
                data = json.load(f)
            self.calories = data.get("calories", {})
            self.daily_goal = data.get("daily_goal", 0)
            self.weeks = data.get("weeks", [])
            self.next_week = data.get("next_week", len(self.weeks) + 1)
        except (FileNotFoundError, json.JSONDecodeError):
            self.calories = {}
            self.daily_goal = 0
            self.weeks = []
            self.next_week = 1

        missing = [w for w in self.weeks if "goal" not in w]
        for w in missing:
            w["goal"] = self.daily_goal
        if missing:
            self.save_data()

    def save_data(self):
        DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
        with open(DATA_FILE, "w") as f:
            json.dump({"calories": self.calories,
                       "daily_goal": self.daily_goal,
                       "weeks": self.weeks,
                       "next_week": self.next_week}, f)

    # SAVING A WEEK

    def save_week_Clicked(self):
        self.hide_all()
        self.week_name.setText(f"Week {self.next_week}")
        self.week_name.show()
        self.confirm_week.show()
        self.back.show()
        self.menu.show()
        self.screen = "weekname"

    def confirm_week_Clicked(self):
        name = self.week_name.text().strip() or f"Week {self.next_week}"
        self.weeks.append({"name": name,
                           "calories": dict(self.calories),
                           "goal": self.daily_goal})
        self.next_week += 1
        self.calories = {}                   # fresh week
        self.save_data()
        self.show_weeks()
        self.week_list.setCurrentRow(len(self.weeks) - 1)

    # SAVED WEEKS

    def weeks_Clicked(self):
        if not self.weeks:
            self.weeks_btn.setText("No saved weeks yet")
            QTimer.singleShot(1500, lambda: self.weeks_btn.setText("Saved Weeks"))
            return
        self.show_weeks()

    def show_weeks(self):
        self.hide_all()
        self.week_list.clear()
        for w in self.weeks:
            self.week_list.addItem(w["name"])
        self.week_list.show()
        self.view_week.show()
        self.delete_week.show()
        self.back.show()
        self.menu.show()
        self.rename_week.show()
        self.screen = "weeks"

    def view_week_Clicked(self):
        row = self.week_list.currentRow()
        if row < 0:
            self.view_week.setText("Select a week")
            QTimer.singleShot(1500, lambda: self.view_week.setText("View"))
            return

        week = self.weeks[row]
        goal = week["goal"]
        cals = week["calories"]

        lines = [f"{week['name']}  (goal: {goal} per day)"]
        for d in DAYS:
            value = cals.get(d)
            if value is None:
                lines.append(f"{d}: -")
            else:
                lines.append(f"{d}: {value} calories ({self.goal_status(value, goal)})")

        total = sum(cals.values())
        lines.append(f"Total Calories: {total} ({self.goal_status(total, goal * 7, weekly=True)})")

        self.hide_all()
        self.week_view.setText("\n".join(lines))
        self.week_view.show()
        self.back.show()
        self.menu.show()
        self.screen = "weekview"

    def delete_week_Clicked(self):
        row = self.week_list.currentRow()
        if row < 0:
            self.delete_week.setText("Select a week")
            QTimer.singleShot(1500, lambda: self.delete_week.setText("Delete"))
            return

        name = self.weeks[row]["name"]
        answer = QMessageBox.question(
            self, "Delete week", f'Delete "{name}"? This can\'t be undone.',
            QMessageBox.Yes | QMessageBox.No)

        if answer == QMessageBox.Yes:
            del self.weeks[row]
            self.save_data()
            if self.weeks:
                self.show_weeks()
            else:
                self.menu_Clicked()

    def goal_status(self, amount, goal, weekly=False):
        label = "Weekly Calorie Goal" if weekly else "Calorie Goal"
        if amount > goal:
            return f"Over {label}"
        if amount < goal:
            return f"Under {label}"
        return f"Hit {label}"

        # SETTINGS

    def show_settings(self):
        self.hide_all()
        self.change_goal_btn.show()
        self.wipe_btn.show()
        self.back.show()
        self.menu.show()
        self.screen = "settings"

    def change_goal_Clicked(self):
        self.hide_all()
        self.goal_edit.setText(str(self.daily_goal) if self.daily_goal else "")
        self.goal_edit.show()
        self.save_goal.show()
        self.save_goal_wipe.show()
        self.back.show()
        self.menu.show()
        self.screen = "goal"

    def apply_goal(self, wipe):
        text = self.goal_edit.text()
        if not text.isdigit() or int(text) == 0:
            self.goal_edit.clear()
            self.goal_edit.setPlaceholderText("Enter a whole number above 0")
            return
        if wipe and not self.confirm_wipe():
            return

        self.daily_goal = int(text)
        if wipe:
            self.calories = {}
        self.save_data()
        self.show_settings()

    def wipe_Clicked(self):
        if not self.calories:
            self.wipe_btn.setText("Nothing to wipe")
            QTimer.singleShot(1500, lambda: self.wipe_btn.setText("Wipe This Week"))
            return
        if self.confirm_wipe():
            self.calories = {}
            self.save_data()
            self.wipe_btn.setText("Week wiped")
            QTimer.singleShot(1500, lambda: self.wipe_btn.setText("Wipe This Week"))

    def confirm_wipe(self):
        if not self.calories:
            return True  # nothing to lose
        answer = QMessageBox.question(
            self, "Wipe this week",
            "Wipe this week's data? Saved weeks are not affected.",
            QMessageBox.Yes | QMessageBox.No)
        return answer == QMessageBox.Yes

    def rename_week_Clicked(self):
        row = self.week_list.currentRow()
        if row < 0:
            self.rename_week.setText("Select a week")
            QTimer.singleShot(1500, lambda: self.rename_week.setText("Rename"))
            return

        old = self.weeks[row]["name"]
        new, ok = QInputDialog.getText(self, "Rename week", "New name:", text=old)
        new = new.strip()

        if ok and new:
            self.weeks[row]["name"] = new
            self.save_data()
            self.show_weeks()
            self.week_list.setCurrentRow(row)    # keep the same week selected


def main():
    if sys.platform == "win32":
        import ctypes
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("cal.recorder.app")

    app = QApplication(sys.argv)
    app.setWindowIcon(QIcon(str(LOGO_FILE)))
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()

