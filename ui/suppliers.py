from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QTableWidget,
    QTableWidgetItem,
    QMessageBox
)

from database.schema import (
    add_supplier,
    get_suppliers,
    delete_supplier
)


class SupplierWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Supplier Management")
        self.setGeometry(250, 120, 700, 500)

        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Supplier Name")

        self.phone_input = QLineEdit()
        self.phone_input.setPlaceholderText("Phone")

        self.address_input = QLineEdit()
        self.address_input.setPlaceholderText("Address")

        self.add_btn = QPushButton("Add Supplier")
        self.delete_btn = QPushButton("Delete Supplier")

        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(
            ["ID", "Name", "Phone", "Address"]
        )

        layout = QVBoxLayout()

        layout.addWidget(QLabel("Supplier Name"))
        layout.addWidget(self.name_input)

        layout.addWidget(QLabel("Phone"))
        layout.addWidget(self.phone_input)

        layout.addWidget(QLabel("Address"))
        layout.addWidget(self.address_input)

        btn_layout = QHBoxLayout()
        btn_layout.addWidget(self.add_btn)
        btn_layout.addWidget(self.delete_btn)

        layout.addLayout(btn_layout)

        layout.addWidget(self.table)

        self.setLayout(layout)

        self.add_btn.clicked.connect(self.add_supplier)
        self.delete_btn.clicked.connect(self.delete_supplier)

        self.load_suppliers()

    def load_suppliers(self):

        suppliers = get_suppliers()

        self.table.setRowCount(len(suppliers))

        for row, supplier in enumerate(suppliers):

            self.table.setItem(row, 0, QTableWidgetItem(str(supplier["supplier_id"])))
            self.table.setItem(row, 1, QTableWidgetItem(supplier["supplier_name"]))
            self.table.setItem(row, 2, QTableWidgetItem(supplier["phone"]))
            self.table.setItem(row, 3, QTableWidgetItem(supplier["address"]))

    def add_supplier(self):

        name = self.name_input.text().strip()
        phone = self.phone_input.text().strip()
        address = self.address_input.text().strip()

        if not name:
            QMessageBox.warning(self, "Error", "Supplier name is required.")
            return

        add_supplier(name, phone, address)

        self.name_input.clear()
        self.phone_input.clear()
        self.address_input.clear()

        self.load_suppliers()

    def delete_supplier(self):

        row = self.table.currentRow()

        if row < 0:
            QMessageBox.warning(self, "Error", "Select a supplier first.")
            return

        supplier_id = int(self.table.item(row, 0).text())

        delete_supplier(supplier_id)

        self.load_suppliers()