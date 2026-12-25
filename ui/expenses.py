from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QPushButton,
    QLineEdit,
    QLabel
)

from database.schema import add_expense


class ExpenseWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Expenses")

        layout = QVBoxLayout()

        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText(
            "Expense Name"
        )

        self.amount_input = QLineEdit()
        self.amount_input.setPlaceholderText(
            "Amount"
        )

        self.save_btn = QPushButton(
            "Save Expense"
        )

        self.save_btn.clicked.connect(
            self.save_expense
        )

        layout.addWidget(QLabel("Expense"))
        layout.addWidget(self.name_input)

        layout.addWidget(QLabel("Amount"))
        layout.addWidget(self.amount_input)

        layout.addWidget(self.save_btn)

        self.setLayout(layout)

    def save_expense(self):

        add_expense(
            self.name_input.text(),
            float(self.amount_input.text())
        )

        self.name_input.clear()
        self.amount_input.clear()