from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QMessageBox
from PyQt5 import QtCore
import sys
import json

try:
    with open("database.json", "r", encoding="utf-8") as f:
        info = json.load(f)
except (FileNotFoundError, json.JSONDecodeError):
    info = {}


class MyAPP(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Login")
        self.setObjectName("MainWindow")
        self.setStyleSheet(
            """QWidget#MainWindow{background-color: #192928;}""")
        self.resize(250, 200)

        self.lbl_text = QLabel(self)
        self.lbl_text.setStyleSheet("font-weight: bold;")
        self.lbl_text.setText(
            '<font color=#20B2AA>Sign in or Crea</font><font color="white">te a Free Account</font>')
        self.lbl_text.setAlignment(QtCore.Qt.AlignCenter)

        self.btn_sign_in = QPushButton("Sign in", self)
        self.btn_sign_in.setFixedSize(250, 25)
        self.btn_sign_in.setStyleSheet(
            """QPushButton {
                background-color: #30A653; color: white;font-size: 12px;font-weight: bold;border: none;border-radius: 5px;}
            QPushButton:hover {
                background-color: #269447;}""")
        self.btn_sign_in.clicked.connect(self.show2)

        self.btn_sign_up = QPushButton("Sign up", self)
        self.btn_sign_up.setFixedSize(250, 25)
        self.btn_sign_up.setStyleSheet(
            """QPushButton {
                background-color: #30A653; color: white;font-size: 12px;font-weight: bold;border: none;border-radius: 5px;}
            QPushButton:hover {
                background-color: #269447;}""")
        self.btn_sign_up.clicked.connect(self.show1)

        layout = QVBoxLayout()

        layout.addWidget(self.lbl_text)
        layout.addWidget(self.btn_sign_in)
        layout.addWidget(self.btn_sign_up)

        self.setLayout(layout)

    def show1(self):
        self.window = Create_Acc()
        self.window.show()

    def show2(self):
        self.window = Sign_in()
        self.window.show()


class Create_Acc(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Create Account")
        self.setObjectName("MainWindow")
        self.setStyleSheet(
            """QWidget#MainWindow{background-color: #192928;}""")
        self.resize(250, 250)

        self.lbl_text = QLabel(self)
        self.lbl_text.setStyleSheet("font-weight: bold;")
        self.lbl_text.setText(
            '<font color=#20B2AA>Crea</font><font color="white">te a Free Account</font>')
        self.lbl_text.setAlignment(QtCore.Qt.AlignCenter)

        self.inp_username = QLineEdit(self)
        self.inp_username.setStyleSheet("border-radius: 5px")
        self.inp_username.setPlaceholderText("Enter Your Username ...")

        self.inp_password = QLineEdit(self)
        self.inp_password.setStyleSheet("border-radius: 5px")
        self.inp_password.setPlaceholderText("Enter Your Password ...")

        self.inp_email = QLineEdit(self)
        self.inp_email.setStyleSheet("border-radius: 5px")
        self.inp_email.setPlaceholderText("Enter Your Email ...")

        self.inp_number = QLineEdit(self)
        self.inp_number.setStyleSheet("border-radius: 5px")
        self.inp_number.setPlaceholderText("Enter Your Phone Number ...")

        self.btn_register = QPushButton("Register", self)
        self.btn_register.setFixedSize(250, 25)
        self.btn_register.setStyleSheet(
            """QPushButton {
                background-color: #30A653; color: white;font-size: 12px;font-weight: bold;border: none;border-radius: 5px;}
            QPushButton:hover {
                background-color: #269447;}""")
        self.btn_register.clicked.connect(self.valid_info)

        self.btn_login = QPushButton(
            "<- I'm already register back to login !!")
        self.btn_login.setStyleSheet(
            """QPushButton {
                border: none; color: white;}
            QPushButton:hover {
                background-color: #008080;}""")
        self.btn_login.clicked.connect(self.close)

        layout = QVBoxLayout()

        layout.addWidget(self.lbl_text)
        layout.addWidget(self.inp_username)
        layout.addWidget(self.inp_password)
        layout.addWidget(self.inp_email)
        layout.addWidget(self.inp_number)
        layout.addWidget(self.btn_register)
        layout.addWidget(self.btn_login)

        self.setLayout(layout)

    def valid_info(self):
        global info
        if len(self.inp_username.text()) == 0:
            QMessageBox().warning(self, "Warning", "Username field is empty!")
            return
        elif len(self.inp_password.text()) == 0:
            QMessageBox().warning(self, "Warning", "Password field is empty!")
            return
        elif len(self.inp_email.text()) == 0:
            QMessageBox().warning(self, "Warning", "Email field is empty!")
            return
        elif len(self.inp_number.text()) == 0:
            QMessageBox().warning(self, "Warning", "Phone Number field is empty!")
            return
        if self.inp_username.text() in info:
            QMessageBox.warning(self, "Error", "This username is taken.")
            return

        info[self.inp_username.text()] = {
            "Password": self.inp_password.text(),
            "Email": self.inp_email.text(),
            "Phone Number": self.inp_number.text()}

        with open("database.json", "w", encoding="utf-8") as f:
            json.dump(info, f, indent=4)

        QMessageBox.information(
            self, "Registration complete", "Registration completed successfully")
        self.close()


class Sign_in(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Sign In")
        self.setObjectName("MainWindow")
        self.setStyleSheet(
            """QWidget#MainWindow{background-color: #192928;}""")
        self.resize(250, 200)

        self.lbl_text = QLabel(self)
        self.lbl_text.setStyleSheet("font-weight: bold")
        self.lbl_text.setText(
            '<font color=#20B2AA>Sign</font><font color="white"> In</font>')
        self.lbl_text.setAlignment(QtCore.Qt.AlignCenter)

        self.inp_username = QLineEdit(self)
        self.inp_username.setStyleSheet("border-radius: 5px")
        self.inp_username.setPlaceholderText("Enter Your Username ...")

        self.inp_password = QLineEdit(self)
        self.inp_password.setStyleSheet("border-radius: 5px")
        self.inp_password.setPlaceholderText("Enter Your Password ...")

        self.btn_login = QPushButton("Login", self)
        self.btn_login.setFixedSize(250, 25)
        self.btn_login.setStyleSheet(
            """QPushButton {
                background-color: #30A653; color: white;font-size: 12px;font-weight: bold;border: none;border-radius: 5px;}
            QPushButton:hover {
                background-color: #269447;}""")
        self.btn_login.clicked.connect(self.valid_info)

        self.btn_back = QPushButton(
            "<- I haven't registered I need to register!!")
        self.btn_back.setStyleSheet(
            """QPushButton {
                border: none; color: white;}
            QPushButton:hover {
                background-color: #008080;}""")
        self.btn_back.clicked.connect(self.close)

        layout = QVBoxLayout()

        layout.addWidget(self.lbl_text)
        layout.addWidget(self.inp_username)
        layout.addWidget(self.inp_password)
        layout.addWidget(self.btn_login)
        layout.addWidget(self.btn_back)

        self.setLayout(layout)

    def valid_info(self):
        if len(self.inp_username.text()) == 0:
            QMessageBox().warning(self, "Warning", "Username field is empty!")
            return
        elif len(self.inp_password.text()) == 0:
            QMessageBox().warning(self, "Warning", "Password field is empty!")
            return
        else:
            try:
                with open("database.json", "r", encoding="utf-8") as f:
                    text = json.load(f)
                    if self.inp_username.text() in text:
                        if self.inp_password.text() == text[self.inp_username.text()]["Password"]:
                            QMessageBox().information(self, "Info", "Successfully logged into the system")
                            self.close()
                            return
                        QMessageBox().warning(self, "Error!", "Error in username or password!")
                    QMessageBox().warning(self, "Error!", "Error in username or password!")
            except FileNotFoundError:
                QMessageBox().warning(self, "Warning", "You haven't registered yet!")


app = QApplication(sys.argv)
myApp = MyAPP()
myApp.show()
sys.exit(app.exec_())
