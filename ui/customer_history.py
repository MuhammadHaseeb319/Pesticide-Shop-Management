from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QTableWidget,
    QTableWidgetItem
)

from database.schema import (
    get_customer_history,
    get_customer_total
)


class CustomerHistoryWindow(QWidget):

    def __init__(self, phone):
        super().__init__()

        self.setWindowTitle(
            "Customer Purchase History"
        )

        layout = QVBoxLayout()

        total = get_customer_total(phone)

        self.total_label = QLabel(
            f"Total Purchases: Rs. {total}"
        )

        layout.addWidget(self.total_label)

        self.table = QTableWidget()
        layout.addWidget(self.table)

        history = get_customer_history(phone)

        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(
            ["Sale ID", "Date", "Amount"]
        )

        self.table.setRowCount(len(history))

        for row, sale in enumerate(history):

            self.table.setItem(
                row, 0,
                QTableWidgetItem(str(sale["sale_id"]))
            )

            self.table.setItem(
                row, 1,
                QTableWidgetItem(str(sale["sale_date"]))
            )

            self.table.setItem(
                row, 2,
                QTableWidgetItem(str(sale["total_amount"]))
            )

        self.setLayout(layout)