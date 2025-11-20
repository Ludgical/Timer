import sys
from PyQt5.QtWidgets import (QLabel, QHBoxLayout, QVBoxLayout, QWidget,
                             QApplication, QPushButton, QLineEdit)
from PyQt5.QtCore import Qt, QTime, QTimer
from PyQt5.QtGui import QIcon


class Timer(QWidget):
    def __init__(self):
        super().__init__()
        self.current_type: str = "Stopwatch"
        self.time = QTime(0, 0, 0, 0)
        self.mode_label = QLabel("Stopwatch", self)
        self.time_label = QLabel("00:00:00.00", self)
        self.start_button: QPushButton = QPushButton("Start", self)
        self.stop_button: QPushButton = QPushButton("Stop ", self)
        self.reset_button: QPushButton = QPushButton("Reset", self)
        self.alarm_button: QPushButton = QPushButton("  Alarm  ", self)
        self.timer_button: QPushButton = QPushButton("  Timer  ", self)
        self.stopwatch_button: QPushButton = QPushButton("Stopwatch", self)
        self.button_types = (self.alarm_button, self.timer_button, self.stopwatch_button)
        self.time_text_box = QLineEdit(self)
        self.submit_button: QPushButton = QPushButton("Submit", self)
        self.alarm_time = QTime(0, 0, 0, 0)
        self.timer: QTimer = QTimer(self)
        self.alarm_timer: QTimer = QTimer(self)
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Python Timer")
        self.setWindowIcon(QIcon("digital clock.png"))

        self.time_label.setAlignment(Qt.AlignCenter)
        self.time_label.setObjectName("time_label")
        self.mode_label.setAlignment(Qt.AlignCenter)
        self.mode_label.setObjectName("mode_label")

        self.time_text_box.setPlaceholderText("HH:MM:SS")

        vbox = QVBoxLayout()
        vbox.addWidget(self.mode_label)
        vbox.addWidget(self.time_label)
        hbox1 = QHBoxLayout()
        hbox1.addWidget(self.start_button)
        hbox1.addWidget(self.stop_button)
        hbox1.addWidget(self.reset_button)
        vbox.addLayout(hbox1)
        hbox2 = QHBoxLayout()
        for button_type in self.button_types:
            hbox2.addWidget(button_type)
        vbox.addLayout(hbox2)
        hbox3 = QHBoxLayout()
        hbox3.addWidget(self.time_text_box)
        hbox3.addWidget(self.submit_button)
        vbox.addLayout(hbox3)
        self.setLayout(vbox)

        self.setStyleSheet("""  
            Timer{
                background-color: black;
            }
            QLabel#time_label{
                margin: 22px;
                background-color: #181818;
                border-radius: 35px;
                color: #10ff10;
                font-size: 100px;
                font-family: source code pro;
                font-weight: bold;
            }
            QLabel#mode_label{
                font-size: 80px;
                font-family: calibri;
                font-weight: bold;
                border: 4px solid;
                border-color: #d0d0d0;
                border-left: L; border-right: O; border-top: L; 
                color: #d0d0d0;
            }
            QPushButton{
                margin: 22px;
                padding: 50px;
                font-family: calibri;
                font-size: 50px;
                font-weight: bold;
                background-color: #909090;
                color: #303030;
                border: 4px outset;
                border-color: #505050;
                border-radius: 20px;
            }
            QPushButton:hover{
                margin: 18px;
                background-color: #808080;
                color: #282828;
            }
            QPushButton:pressed{
                margin: 20px;
                background-color: #707070;
                color: #202020;
            }
            QLineEdit{
                margin: 22px;
                font-size: 50px;
                border-radius: 36px;
                padding: 15px;
            }

        """)

        for button_type in self.button_types:
            button_type.setStyleSheet("""
                margin: 16px;
                padding: 30px;
                font-family: calibri;
                font-size: 35px;
                font-weight: bold;
                background-color: skyblue;
                color: #3030e0;
                border: 2px solid;
                border-color: #blue;
            """)

        self.submit_button.setStyleSheet("""
            margin: 22px;
            border: 0px;
            padding: 15px;
            border-radius: 36px;
        """)

        self.alarm_button.clicked.connect(lambda: self.type_clicked("Alarm"))
        self.timer_button.clicked.connect(lambda: self.type_clicked("Timer"))
        self.stopwatch_button.clicked.connect(lambda: self.type_clicked("Stopwatch"))

        self.start_button.clicked.connect(self.start)
        self.stop_button.clicked.connect(self.stop)
        self.reset_button.clicked.connect(self.reset)

        self.submit_button.clicked.connect(lambda: self.on_submit(self.time_text_box.text()))

        self.timer.timeout.connect(self.inc_or_dec_time)

        self.alarm_timer.timeout.connect(self.check_alarm)

    def start(self):
        self.timer.start(10)

    def stop(self):
        self.timer.stop()

    def reset(self):
        self.timer.stop()
        self.time = QTime(0, 0, 0, 0)
        self.update_display()

    @staticmethod
    def format_time(time: QTime):
        ms = time.msec() // 10
        return f"{time.hour():0>2}:{time.minute():0>2}:{time.second():0>2}.{ms:0>2}"

    def inc_or_dec_time(self):
        if self.current_type == "Stopwatch" or self.current_type == "Alarm":
            self.time = self.time.addMSecs(10)
        elif self.current_type == "Timer":
            self.time = self.time.addMSecs(-10)
            if self.time == QTime(0, 0, 0, 0):
                print("Time's up!")
                self.stop()
        self.update_display()

    def update_display(self):
        self.time_label.setText(Timer.format_time(self.time))

    def type_clicked(self, text):
        self.stop()
        self.alarm_timer.stop()
        self.time = QTime(0, 0, 0, 0)
        self.update_display()
        self.current_type = text
        self.mode_label.setText(text)
        if self.current_type == "Alarm":
            self.time = QTime.currentTime()
            self.start()
            self.alarm_timer.start(1000)

    def on_submit(self, time_str):
        if time_str == "":
            print("You didn't enter a time")
            return
        time_list = time_str.split(":")
        if not len(time_list) == 3:
            print("Use this format: HH:MM:SS")
            return
        for i in range(3):
            try:
                time_list[i] = int(time_list[i])
            except ValueError:
                print("That is not a valid time")
                return

        if self.current_type == "Timer":
            self.timer.stop()
            self.time = QTime(time_list[0], time_list[1], time_list[2], 0)
            self.update_display()
        elif self.current_type == "Alarm":
            self.alarm_time = QTime(time_list[0], time_list[1], time_list[2], 0)

    def check_alarm(self):
        if Timer.times_equal(self.time, self.alarm_time):
            print("Ding Dong!")

    @staticmethod
    def times_equal(time_1: QTime, time_2: QTime):
        if time_1.hour() == time_2.hour():
            if time_1.minute() == time_2.minute():
                if time_1.second() == time_2.second():
                    return True
        return False


if __name__ == '__main__':
    app = QApplication(sys.argv)
    stopwatch = Timer()
    stopwatch.show()
    sys.exit(app.exec_())