from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QTableWidget,
    QTableWidgetItem
)

from database.schema import get_purchase_history


class PurchaseHistoryWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Purchase History")
        self.resize(700, 500)

        layout = QVBoxLayout()

        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels([
            "ID",
            "Date",
            "Supplier",
            "Product",
            "Qty",
            "Cost"
        ])

        layout.addWidget(self.table)

        self.setLayout(layout)

        self.load_data()

    def load_data(self):

        purchases = get_purchase_history()

        self.table.setRowCount(len(purchases))

        for row, p in enumerate(purchases):

            self.table.setItem(row, 0, QTableWidgetItem(str(p[0])))
            self.table.setItem(row, 1, QTableWidgetItem(str(p[1])))
            self.table.setItem(row, 2, QTableWidgetItem(str(p[2])))
            self.table.setItem(row, 3, QTableWidgetItem(str(p[3])))
            self.table.setItem(row, 4, QTableWidgetItem(str(p[4])))
            self.table.setItem(row, 5, QTableWidgetItem(str(p[5])))