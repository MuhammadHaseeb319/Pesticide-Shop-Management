
from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QMessageBox
)

from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt

from ui.dashboard import Dashboard

class LoginWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Login")
        self.resize(420, 350)
        self.setMinimumSize(400, 320)

        layout = QVBoxLayout()
        layout.setSpacing(15)
        layout.setContentsMargins(40,40,40,40)
        logo = QLabel()

        pix = QPixmap("assets/logo.png")

        logo.setPixmap(
        pix.scaled(
        120,
        120,
        Qt.AspectRatioMode.KeepAspectRatio
    )
)

        logo.setAlignment(Qt.AlignmentFlag.AlignCenter)

        layout.addWidget(logo)
        title = QLabel("Pesticide Shop")

        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        title.setStyleSheet("""

          font-size:24px;

          font-weight:bold;

         color:#2E7D32;

           """)

        layout.addWidget(title)
        subtitle = QLabel("Management System")

        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)

        subtitle.setStyleSheet("""

font-size:13px;

color:gray;

""")

        layout.addWidget(subtitle)

        self.user_input = QLineEdit()
        self.user_input.setFixedHeight(38)
        self.user_input.setPlaceholderText("Username")

        self.pass_input = QLineEdit()
        self.pass_input.setFixedHeight(38)
        self.pass_input.setPlaceholderText("Password")
        self.pass_input.setEchoMode(QLineEdit.EchoMode.Password)

        self.login_btn = QPushButton("Login")
        self.login_btn.setFixedHeight(45)

        layout.addWidget(QLabel("Username"))
        layout.addWidget(self.user_input)

        layout.addWidget(QLabel("Password"))
        layout.addWidget(self.pass_input)

        layout.addWidget(self.login_btn)

        self.setLayout(layout)
        self.setStyleSheet("""

QWidget{

background:#F4F6F8;

font-family:Segoe UI;

}

QLineEdit{

border:2px solid #4CAF50;

border-radius:10px;

padding:8px;

font-size:13px;

background:white;

}

QLineEdit:focus{

border:2px solid #2E7D32;

}

QPushButton{

background:#2E7D32;

color:white;

border-radius:10px;

font-size:14px;

font-weight:bold;

}

QPushButton:hover{

background:#43A047;

}

QLabel{

font-size:12px;

}

""")

        self.login_btn.clicked.connect(self.login)

    def login(self):

      username = self.user_input.text().strip()
      password = self.pass_input.text().strip()

      if username == "admin" and password == "4321":
        self.dashboard = Dashboard()
        self.dashboard.show()
        self.close()

      else:
        QMessageBox.warning(
            self,
            "Login Failed",
            "Invalid Username or Password"
        )