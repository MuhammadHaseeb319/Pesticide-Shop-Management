from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QMessageBox,
    QTableWidget,
    QTableWidgetItem
)

from database.schema import (
    add_product,
    get_products,
    search_products,
    delete_product,
    update_product
)


class ProductWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Product Management")
        self.setGeometry(200, 100, 900, 600)

        self.selected_product_id = None

        # Inputs
        self.code_input = QLineEdit()
        self.name_input = QLineEdit()
        self.company_input = QLineEdit()
        self.purchase_input = QLineEdit()
        self.sale_input = QLineEdit()
        self.stock_input = QLineEdit()

        self.code_input.setPlaceholderText("Product Code")
        self.name_input.setPlaceholderText("Product Name")
        self.company_input.setPlaceholderText("Company Name")
        self.purchase_input.setPlaceholderText("Purchase Price")
        self.sale_input.setPlaceholderText("Sale Price")
        self.stock_input.setPlaceholderText("Stock Quantity")

        # Buttons
        self.save_button = QPushButton("Save Product")
        self.update_button = QPushButton("Update Product")
        self.delete_button = QPushButton("Delete Product")
        self.search_button = QPushButton("Search")

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search Product")

        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(7)

        self.table.setHorizontalHeaderLabels([
            "ID",
            "Code",
            "Name",
            "Company",
            "Purchase",
            "Sale",
            "Stock"
        ])

        # Signals
        self.table.cellClicked.connect(
            self.load_selected_product
        )

        self.save_button.clicked.connect(
            self.save_product
        )

        self.update_button.clicked.connect(
            self.update_product_data
        )

        self.delete_button.clicked.connect(
            self.delete_selected
        )

        self.search_button.clicked.connect(
            self.search_product
        )

        # Layouts
        main_layout = QHBoxLayout()
        form_layout = QVBoxLayout()
        table_layout = QVBoxLayout()

        form_layout.addWidget(QLabel("Product Code"))
        form_layout.addWidget(self.code_input)

        form_layout.addWidget(QLabel("Product Name"))
        form_layout.addWidget(self.name_input)

        form_layout.addWidget(QLabel("Company"))
        form_layout.addWidget(self.company_input)

        form_layout.addWidget(QLabel("Purchase Price"))
        form_layout.addWidget(self.purchase_input)

        form_layout.addWidget(QLabel("Sale Price"))
        form_layout.addWidget(self.sale_input)

        form_layout.addWidget(QLabel("Stock Quantity"))
        form_layout.addWidget(self.stock_input)

        form_layout.addWidget(self.save_button)
        form_layout.addWidget(self.update_button)

        table_layout.addWidget(self.search_input)
        table_layout.addWidget(self.search_button)
        table_layout.addWidget(self.table)
        table_layout.addWidget(self.delete_button)

        main_layout.addLayout(form_layout, 1)
        main_layout.addLayout(table_layout, 2)

        self.setLayout(main_layout)

        self.load_products()

    # Load Products
    def load_products(self):

        products = get_products()

        self.table.setRowCount(len(products))

        for row, product in enumerate(products):

            self.table.setItem(
                row, 0,
                QTableWidgetItem(
                    str(product["product_id"])
                )
            )

            self.table.setItem(
                row, 1,
                QTableWidgetItem(
                    product["product_code"]
                )
            )

            self.table.setItem(
                row, 2,
                QTableWidgetItem(
                    product["product_name"]
                )
            )

            self.table.setItem(
                row, 3,
                QTableWidgetItem(
                    product["company_name"] or ""
                )
            )

            self.table.setItem(
                row, 4,
                QTableWidgetItem(
                    str(product["purchase_price"])
                )
            )

            self.table.setItem(
                row, 5,
                QTableWidgetItem(
                    str(product["sale_price"])
                )
            )

            self.table.setItem(
                row, 6,
                QTableWidgetItem(
                    str(product["stock_qty"])
                )
            )

    # Select Product
    def load_selected_product(self, row, column):

        self.selected_product_id = int(
            self.table.item(row, 0).text()
        )

        self.code_input.setText(
            self.table.item(row, 1).text()
        )

        self.name_input.setText(
            self.table.item(row, 2).text()
        )

        self.company_input.setText(
            self.table.item(row, 3).text()
        )

        self.purchase_input.setText(
            self.table.item(row, 4).text()
        )

        self.sale_input.setText(
            self.table.item(row, 5).text()
        )

        self.stock_input.setText(
            self.table.item(row, 6).text()
        )

    # Save Product
    def save_product(self):

        try:

            add_product(
                self.code_input.text(),
                self.name_input.text(),
                self.company_input.text(),
                float(self.purchase_input.text()),
                float(self.sale_input.text()),
                int(self.stock_input.text())
            )

            QMessageBox.information(
                self,
                "Success",
                "Product Added Successfully"
            )

            self.clear_fields()
            self.load_products()

        except Exception as e:

            QMessageBox.warning(
                self,
                "Error",
                str(e)
            )

    # Update Product
    def update_product_data(self):

        if not self.selected_product_id:

            QMessageBox.warning(
                self,
                "Warning",
                "Select a product first"
            )

            return

        update_product(
            self.selected_product_id,
            self.code_input.text(),
            self.name_input.text(),
            self.company_input.text(),
            float(self.purchase_input.text()),
            float(self.sale_input.text()),
            int(self.stock_input.text())
        )

        QMessageBox.information(
            self,
            "Success",
            "Product Updated"
        )

        self.clear_fields()
        self.load_products()

    # Delete Product
    def delete_selected(self):

      row = self.table.currentRow()

      if row < 0:
        QMessageBox.warning(self, "Warning", "Select product")
        return

      product_id = int(self.table.item(row, 0).text())

      delete_product(product_id)

      QMessageBox.information(self, "Success", "Product Deleted")
      self.load_products()

    # Search Product
    def search_product(self):

        keyword = self.search_input.text()

        if keyword == "":
            self.load_products()
            return

        products = search_products(keyword)

        self.table.setRowCount(len(products))

        for row, product in enumerate(products):

            self.table.setItem(
                row, 0,
                QTableWidgetItem(
                    str(product["product_id"])
                )
            )

            self.table.setItem(
                row, 1,
                QTableWidgetItem(
                    product["product_code"]
                )
            )

            self.table.setItem(
                row, 2,
                QTableWidgetItem(
                    product["product_name"]
                )
            )

            self.table.setItem(
                row, 3,
                QTableWidgetItem(
                    product["company_name"] or ""
                )
            )

            self.table.setItem(
                row, 4,
                QTableWidgetItem(
                    str(product["purchase_price"])
                )
            )

            self.table.setItem(
                row, 5,
                QTableWidgetItem(
                    str(product["sale_price"])
                )
            )

            self.table.setItem(
                row, 6,
                QTableWidgetItem(
                    str(product["stock_qty"])
                )
            )

    # Clear Fields
    def clear_fields(self):

        self.selected_product_id = None

        self.code_input.clear()
        self.name_input.clear()
        self.company_input.clear()
        self.purchase_input.clear()
        self.sale_input.clear()
        self.stock_input.clear()