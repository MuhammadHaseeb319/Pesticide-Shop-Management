from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QTableWidget,
    QTableWidgetItem
)

from database.schema import get_top_products


class TopProductsWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle(
            "Top Selling Products"
        )

        layout = QVBoxLayout()

        self.table = QTableWidget()

        layout.addWidget(self.table)

        self.setLayout(layout)

        products = get_top_products()

        self.table.setColumnCount(2)
        self.table.setHorizontalHeaderLabels(
            ["Product", "Qty Sold"]
        )

        self.table.setRowCount(len(products))

        for row, p in enumerate(products):

            self.table.setItem(
                row, 0,
                QTableWidgetItem(
                    p["product_name"]
                )
            )

            self.table.setItem(
                row, 1,
                QTableWidgetItem(
                    str(p["qty"])
                )
            )