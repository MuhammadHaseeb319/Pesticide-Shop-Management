from PyQt6.QtWidgets import (
    QWidget, QLabel, QPushButton, QLineEdit,
    QVBoxLayout, QHBoxLayout, QTableWidget,
    QTableWidgetItem, QMessageBox, QComboBox
)
from datetime import datetime
import os

from PyQt6.QtPrintSupport import QPrinter, QPrintDialog
from PyQt6.QtGui import QTextDocument

from utils.receipt import generate_receipt
from utils.invoice import generate_invoice

from database.schema import (
    search_products,
    get_product_by_id,
    save_sale,
    save_sale_item,
    reduce_stock,
    get_last_invoice_id,
    save_customer
)


class BillingWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Billing System")
        self.setGeometry(200, 100, 900, 600)

        # ---------------- DATA ----------------
        self.bill_items = []
        self.grand_total = 0

        invoice_id = get_last_invoice_id() + 1
        self.invoice_label = QLabel(f"Invoice # {invoice_id}")

        # ---------------- INPUTS ----------------
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search Product Name...")

        self.product_combo = QComboBox()

        self.qty_input = QLineEdit()
        self.qty_input.setPlaceholderText("Quantity")

        self.customer_name = QLineEdit()
        self.customer_name.setPlaceholderText("Customer Name")

        self.customer_phone = QLineEdit()
        self.customer_phone.setPlaceholderText("Customer Phone")

        # ---------------- BUTTONS ----------------
        self.add_button = QPushButton("Add Item")
        self.remove_button = QPushButton("Remove Item")
        self.save_button = QPushButton("Save Bill")
        self.print_btn = QPushButton("Print Bill")

        # ---------------- TABLE ----------------
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(
            ["Code", "Name", "Qty", "Price", "Total"]
        )

        self.total_label = QLabel("Grand Total: 0")

        # ---------------- LAYOUT ----------------
        main_layout = QVBoxLayout()

        input_layout = QHBoxLayout()
        input_layout.addWidget(self.search_input)
        input_layout.addWidget(self.product_combo)
        input_layout.addWidget(self.qty_input)
        input_layout.addWidget(self.add_button)

        customer_layout = QHBoxLayout()
        customer_layout.addWidget(self.customer_name)
        customer_layout.addWidget(self.customer_phone)

        btn_layout = QHBoxLayout()
        btn_layout.addWidget(self.remove_button)
        btn_layout.addWidget(self.save_button)
        btn_layout.addWidget(self.print_btn)

        main_layout.addWidget(self.invoice_label)
        main_layout.addLayout(input_layout)
        main_layout.addLayout(customer_layout)
        main_layout.addWidget(self.table)
        main_layout.addWidget(self.total_label)
        main_layout.addLayout(btn_layout)

        self.setLayout(main_layout)

        # ---------------- SIGNALS ----------------
        self.add_button.clicked.connect(self.add_item)
        self.remove_button.clicked.connect(self.remove_item)
        self.save_button.clicked.connect(self.save_bill)
        self.print_btn.clicked.connect(self.print_bill)
        self.search_input.textChanged.connect(self.search_product)

    # ---------------- SEARCH ----------------
    def search_product(self):

        text = self.search_input.text().strip()
        self.product_combo.clear()

        if len(text) < 2:
            return

        products = search_products(text)

        for p in products:
            self.product_combo.addItem(
                f"{p['product_name']} ({p['product_code']})",
                p["product_id"]
            )

    # ---------------- ADD ITEM ----------------
    def add_item(self):

        if not self.qty_input.text().isdigit():
            QMessageBox.warning(self, "Error", "Invalid quantity")
            return

        qty = int(self.qty_input.text())

        product_id = self.product_combo.currentData()

        if not product_id:
            QMessageBox.warning(self, "Error", "Select product")
            return

        product = get_product_by_id(product_id)

        if not product:
            QMessageBox.warning(self, "Error", "Product not found")
            return

        if qty > product["stock_qty"]:
            QMessageBox.warning(self, "Stock Error", "Not enough stock")
            return

        code = product["product_code"]

        for item in self.bill_items:
            if item["code"] == code:
                item["qty"] += qty
                item["total"] = item["qty"] * item["price"]
                self.refresh_table()
                return

        self.bill_items.append({
            "product_id": product["product_id"],
            "code": product["product_code"],
            "name": product["product_name"],
            "qty": qty,
            "price": product["sale_price"],
            "total": qty * product["sale_price"]
        })

        self.refresh_table()

    # ---------------- TABLE ----------------
    def refresh_table(self):

        self.table.setRowCount(len(self.bill_items))
        self.grand_total = 0

        for row, item in enumerate(self.bill_items):

            self.table.setItem(row, 0, QTableWidgetItem(item["code"]))
            self.table.setItem(row, 1, QTableWidgetItem(item["name"]))
            self.table.setItem(row, 2, QTableWidgetItem(str(item["qty"])))
            self.table.setItem(row, 3, QTableWidgetItem(str(item["price"])))
            self.table.setItem(row, 4, QTableWidgetItem(str(item["total"])))

            self.grand_total += item["total"]

        self.total_label.setText(f"Grand Total: {self.grand_total}")

    # ---------------- REMOVE ----------------
    def remove_item(self):

        row = self.table.currentRow()

        if row < 0:
            QMessageBox.warning(self, "Warning", "Select item to remove")
            return

        self.bill_items.pop(row)
        self.refresh_table()

    # ---------------- SAVE BILL ----------------
    def save_bill(self):

        if not self.bill_items:
            QMessageBox.warning(self, "Warning", "Bill is empty")
            return

        name = self.customer_name.text().strip()
        phone = self.customer_phone.text().strip()

        if name and phone:
            save_customer(name, phone)

        sale_id = save_sale(self.grand_total, phone)

        for item in self.bill_items:

            save_sale_item(
                sale_id,
                item["product_id"],
                item["qty"],
                item["price"],
                item["total"]
            )

            reduce_stock(item["product_id"], item["qty"])

        generate_receipt(
            sale_id,
            self.bill_items,
            self.grand_total,
            name,
            phone
        )

        generate_invoice(
    sale_id,
    self.bill_items,
    self.grand_total,
    name,
    phone
)
        QMessageBox.information(self, "Success", "Bill Saved Successfully")

        self.bill_items.clear()
        self.refresh_table()
        self.customer_name.clear()
        self.customer_phone.clear()
        self.search_input.clear()
        self.product_combo.clear()
        self.qty_input.clear()

    # ---------------- PRINT BILL ----------------
    def print_bill(self):

      if not self.bill_items:
        QMessageBox.warning(self, "Error", "No bill to print")
        return

      now = datetime.now()

      date = now.strftime("%d-%m-%Y")
      time = now.strftime("%I:%M %p")

      rows = ""

      sr = 1

      for item in self.bill_items:

        rows += f"""
        <tr>
            <td align="center">{sr}</td>
            <td>{item['name']}</td>
            <td align="center">{item['qty']}</td>
            <td align="right">{item['price']}</td>
            <td align="right">{item['total']}</td>
        </tr>
        """

        sr += 1

      logo_html = ""

      if os.path.exists("logo.png"):
        logo_html = """
        <div style="text-align:center;">
            <img src="logo.png" width="90">
        </div>
        """

      html = f"""
      <html>

      <body style="font-family:Arial;">

     {logo_html}

    <h1 align="center">
    ABDULLAH HASEEB TRADERS
    </h1>

    <h3 align="center">
    Pesticide Shop
    </h3>

    <p align="center">

    <b>Owner :</b> Muhammad Wakeel<br>

    <b>Address :</b> Gojra Road Khoi Adda Jhang<br>

    <b>Phone :</b> 03473287669<br>

    <b>WhatsApp :</b> 03703005652<br>

    <b>Email :</b> mohammadhaseeb.685@gmail.com

    </p>

    <hr>

    <table width="100%">

    <tr>

    <td><b>Invoice :</b> {self.invoice_label.text()}</td>

    <td align="right"><b>Date :</b> {date}</td>

    </tr>

    <tr>

    <td><b>Customer :</b> {self.customer_name.text()}</td>

    <td align="right"><b>Time :</b> {time}</td>

    </tr>

    <tr>

    <td><b>Phone :</b> {self.customer_phone.text()}</td>

    </tr>

    </table>

    <br>

    <table border="1" width="100%" cellspacing="0" cellpadding="6">

    <tr bgcolor="#DDDDDD">

    <th>Sr</th>

    <th>Product</th>

    <th>Qty</th>

    <th>Rate</th>

    <th>Total</th>

    </tr>

      {rows}

    </table>

    <br>

    <h2 align="right">

    Grand Total : Rs. {self.grand_total:.2f}

    </h2>

    <hr>

    <p align="center">

    <b>Thank You For Your Business</b><br>

    Visit Again

    </p>

    </body>

    </html>
    """

      doc = QTextDocument()

      doc.setHtml(html)

      printer = QPrinter()

      dialog = QPrintDialog(printer, self)

      if dialog.exec() == QPrintDialog.DialogCode.Accepted:
        doc.print(printer)