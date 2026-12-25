from PyQt6.QtWidgets import (
    QWidget, QLabel, QPushButton, QComboBox,
    QLineEdit, QVBoxLayout, QTableWidget,
    QTableWidgetItem, QMessageBox
)

from database.schema import (
    get_suppliers,
    get_products,
    save_purchase,
    save_purchase_item,
    increase_stock   # ✅ FIX ADDED
)


class PurchaseWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Purchase Entry")
        self.setGeometry(200, 100, 900, 600)

        # ---------------- DATA ----------------
        self.items = []
        self.grand_total = 0

        # ---------------- UI ----------------
        layout = QVBoxLayout()

        layout.addWidget(QLabel("Supplier"))
        self.supplier_combo = QComboBox()
        layout.addWidget(self.supplier_combo)

        layout.addWidget(QLabel("Product"))
        self.product_combo = QComboBox()
        layout.addWidget(self.product_combo)

        layout.addWidget(QLabel("Quantity"))
        self.qty_input = QLineEdit()
        layout.addWidget(self.qty_input)

        layout.addWidget(QLabel("Purchase Price"))
        self.price_input = QLineEdit()
        layout.addWidget(self.price_input)

        self.add_btn = QPushButton("Add Item")
        self.save_btn = QPushButton("Save Purchase")

        layout.addWidget(self.add_btn)

        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(
            ["Product", "Qty", "Price", "Subtotal"]
        )

        layout.addWidget(self.table)

        self.total_label = QLabel("Grand Total: 0")
        layout.addWidget(self.total_label)

        layout.addWidget(self.save_btn)

        self.setLayout(layout)

        # ---------------- LOAD DATA ----------------
        self.load_suppliers()
        self.load_products()

        # ---------------- SIGNALS ----------------
        self.add_btn.clicked.connect(self.add_item)
        self.save_btn.clicked.connect(self.save_purchase)

    # ---------------- LOAD SUPPLIERS ----------------
    def load_suppliers(self):

        suppliers = get_suppliers()
        self.supplier_combo.clear()

        for s in suppliers:
            self.supplier_combo.addItem(
                s["supplier_name"],
                s["supplier_id"]
            )

    # ---------------- LOAD PRODUCTS ----------------
    def load_products(self):

        products = get_products()
        self.product_combo.clear()

        for p in products:
            self.product_combo.addItem(
                p["product_name"],
                p["product_id"]
            )

    # ---------------- ADD ITEM ----------------
    def add_item(self):

        product_id = self.product_combo.currentData()
        product_name = self.product_combo.currentText()

        qty_text = self.qty_input.text().strip()
        price_text = self.price_input.text().strip()

        # validation
        if not qty_text.isdigit():
            QMessageBox.warning(self, "Error", "Enter valid quantity")
            return

        if not price_text:
            QMessageBox.warning(self, "Error", "Enter price")
            return

        qty = int(qty_text)
        price = float(price_text)

        if qty <= 0 or price <= 0:
            QMessageBox.warning(self, "Error", "Values must be greater than 0")
            return

        # duplicate check
        for item in self.items:
            if item["product_id"] == product_id:
                item["qty"] += qty
                item["subtotal"] = item["qty"] * item["price"]
                self.refresh_table()
                self.qty_input.clear()
                self.price_input.clear()
                return

        # add new item
        self.items.append({
            "product_id": product_id,
            "name": product_name,
            "qty": qty,
            "price": price,
            "subtotal": qty * price
        })

        self.refresh_table()

        self.qty_input.clear()
        self.price_input.clear()

    # ---------------- TABLE ----------------
    def refresh_table(self):

        self.table.setRowCount(len(self.items))
        self.grand_total = 0

        for row, item in enumerate(self.items):

            self.table.setItem(row, 0, QTableWidgetItem(item["name"]))
            self.table.setItem(row, 1, QTableWidgetItem(str(item["qty"])))
            self.table.setItem(row, 2, QTableWidgetItem(str(item["price"])))
            self.table.setItem(row, 3, QTableWidgetItem(str(item["subtotal"])))

            self.grand_total += item["subtotal"]

        self.total_label.setText(f"Grand Total: {self.grand_total}")

    # ---------------- SAVE PURCHASE ----------------
    def save_purchase(self):

        if not self.items:
            QMessageBox.warning(self, "Error", "No items added")
            return

        supplier_id = self.supplier_combo.currentData()

        purchase_id = save_purchase(supplier_id, self.grand_total)

        for item in self.items:

            save_purchase_item(
                purchase_id,
                item["product_id"],
                item["qty"],
                item["price"],
                item["subtotal"]
            )

            # ✅ IMPORTANT FIX: INCREASE STOCK (NOT reduce)
            increase_stock(item["product_id"], item["qty"])

        # reset
        self.items.clear()
        self.refresh_table()

        self.qty_input.clear()
        self.price_input.clear()

        self.grand_total = 0
        self.total_label.setText("Grand Total: 0")

        QMessageBox.information(self, "Success", "Purchase Saved Successfully")