from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel
)

from database.schema import get_low_stock_products
import csv
from PyQt6.QtWidgets import QFileDialog
from database.schema import get_products

class LowStockWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Low Stock Alert")

        layout = QVBoxLayout()

        products = get_low_stock_products()

        if not products:
            layout.addWidget(
                QLabel("No Low Stock Products")
            )

        for product in products:

            layout.addWidget(
                QLabel(
                    f"{product['product_name']} : {product['stock_qty']}"
                )
            )

        self.setLayout(layout)
    def export_csv(self):

     file_path, _ = QFileDialog.getSaveFileName(
        self,
        "Save Stock Report",
        "",
        "CSV Files (*.csv)"
    )

     if not file_path:
        return

     products = get_products()

     with open(file_path, "w", newline="") as file:
         writer = csv.writer(file)

         writer.writerow(["ID", "Name", "Code", "Stock", "Price"])

         for p in products:
            writer.writerow([
                p["product_id"],
                p["product_name"],
                p["product_code"],
                p["stock_qty"],
                p["sale_price"]
            ])

     print("CSV Exported:", file_path)    