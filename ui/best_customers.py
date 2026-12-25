from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QTableWidget,
    QTableWidgetItem
)

from database.schema import get_best_customers


class BestCustomersWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Best Customers")
        self.resize(500, 400)

        layout = QVBoxLayout()

        self.table = QTableWidget()
        self.table.setColumnCount(2)
        self.table.setHorizontalHeaderLabels(
            ["Phone", "Total Purchase"]
        )

        customers = get_best_customers()

        self.table.setRowCount(len(customers))

        for row, customer in enumerate(customers):

            self.table.setItem(
                row,
                0,
                QTableWidgetItem(str(customer["customer_phone"]))
            )

            self.table.setItem(
                row,
                1,
                QTableWidgetItem(str(customer["total"]))
            )

        layout.addWidget(self.table)

        self.setLayout(layout)