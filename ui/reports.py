from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QTableWidget,
    QTableWidgetItem,
    QDateEdit
)

from PyQt6.QtCore import QDate
from database.schema import (
    get_all_sales,
    get_sales_by_date
)
from PyQt6.QtWidgets import QFileDialog, QMessageBox
import csv


class ReportsWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Reports")
        self.resize(800, 500)

        layout = QVBoxLayout()
        filter_layout = QHBoxLayout()

        self.from_date = QDateEdit()
        self.to_date = QDateEdit()

        self.from_date.setCalendarPopup(True)
        self.to_date.setCalendarPopup(True)

        self.from_date.setDate(QDate.currentDate())
        self.to_date.setDate(QDate.currentDate())

        filter_layout.addWidget(QLabel("From"))
        filter_layout.addWidget(self.from_date)
  
        filter_layout.addWidget(QLabel("To"))
        filter_layout.addWidget(self.to_date)

        layout.addLayout(filter_layout)

        self.title = QLabel("Sales Report")
        layout.addWidget(self.title)

        self.table = QTableWidget()
        layout.addWidget(self.table)

        self.refresh_btn = QPushButton("Load Report")
        layout.addWidget(self.refresh_btn)
        self.total_label = QLabel("Total Sales: Rs. 0")
        self.export_btn = QPushButton("Export CSV")
        layout.addWidget(self.export_btn)
        layout.addWidget(self.total_label)

        self.refresh_btn.clicked.connect(self.load_report)
        self.total_label = QLabel("Total Sales: Rs. 0")
        layout.addWidget(self.total_label)
        self.export_btn.clicked.connect(self.export_csv)

        self.setLayout(layout)

    def load_report(self):

      from_date = self.from_date.date().toString("yyyy-MM-dd")
      to_date = self.to_date.date().toString("yyyy-MM-dd")

      sales = get_sales_by_date(from_date, to_date)
      self.sales = sales
      self.table.setColumnCount(3)
      self.table.setHorizontalHeaderLabels([
        "Sale ID",
        "Date",
        "Total"
    ])

      self.table.setRowCount(len(sales))

      grand_total = 0
  
      for row, sale in enumerate(sales):

        self.table.setItem(
            row, 0,
            QTableWidgetItem(str(sale["sale_id"]))
        )

        self.table.setItem(
            row, 1,
            QTableWidgetItem(sale["sale_date"])
        )

        self.table.setItem(
            row, 2,
            QTableWidgetItem(str(sale["total_amount"]))
        )

        grand_total += sale["total_amount"]

      self.total_label.setText(
        f"Total Sales: Rs. {grand_total}"
    )
    def export_csv(self):

      if not hasattr(self, "sales") or not self.sales:
        QMessageBox.warning(
            self,
            "No Data",
            "Load a report first."
        )
        return

      filename, _ = QFileDialog.getSaveFileName(
         self,
        "Save Report",
        "sales_report.csv",
        "CSV Files (*.csv)"
    )

      if not filename:
        return

      with open(filename, "w", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Sale ID",
            "Date",
            "Total"
        ])

        for sale in self.sales:

            writer.writerow([
                sale["sale_id"],
                sale["sale_date"],
                sale["total_amount"]
            ])

      QMessageBox.information(
        self,
        "Success",
        "Report exported successfully."
    )  