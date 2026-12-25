from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QTableWidget,
    QTableWidgetItem
)

from database.schema import get_customers
from ui.customer_history import CustomerHistoryWindow


class CustomerWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Customers")

        layout = QVBoxLayout()

        self.table = QTableWidget()
        layout.addWidget(self.table)
        self.table.cellDoubleClicked.connect(
        self.open_history
)

        self.setLayout(layout)

        self.load_data()

    def load_data(self):

        customers = get_customers()

        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(
            ["ID", "Name", "Phone"]
        )

        self.table.setRowCount(len(customers))

        for row, c in enumerate(customers):

            self.table.setItem(
                row, 0,
                QTableWidgetItem(str(c["customer_id"]))
            )

            self.table.setItem(
                row, 1,
                QTableWidgetItem(c["customer_name"])
            )

            self.table.setItem(
                row, 2,
                QTableWidgetItem(c["customer_phone"])
            )
    def open_history(self, row, column):

      phone = self.table.item(
        row,
        2
    ).text()

      self.history_window = CustomerHistoryWindow(
        phone
    )

      self.history_window.show()        