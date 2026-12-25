from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QTableWidget,
    QTableWidgetItem,
    QLineEdit,
    QPushButton,
    QHBoxLayout
)

from database.schema import get_all_sales


class SalesHistoryWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Sales History")

        layout = QVBoxLayout()
        self.search_input = QLineEdit()
        self.search_btn = QPushButton("Search")
        layout.addWidget(self.search_input)
        layout.addWidget(self.search_btn)

        self.table = QTableWidget()
        self.table.setColumnCount(3)

        self.table.setHorizontalHeaderLabels([
            "Sale ID",
            "Date",
            "Amount"
        ])
    

        layout.addWidget(self.table)

        self.setLayout(layout)

        self.load_sales()

    def load_sales(self):

        rows = get_all_sales()

        self.table.setRowCount(len(rows))

        for row, sale in enumerate(rows):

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
    def search_sale(self):

       keyword = self.search_input.text()

       sales = search_sales(keyword)

       self.load_sales(sales)        