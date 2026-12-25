from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QFileDialog,
    QVBoxLayout,
    QGridLayout,
    QHBoxLayout,
    QFrame,
    QSizePolicy,
    QListWidget,
    QListWidgetItem,
    QMessageBox
)
import csv
from PyQt6.QtGui import QPixmap
from database.schema import (
    get_today_sales,
    get_total_products,
    get_stock_value,
    get_profit_report,
    get_low_stock_products,
    get_out_of_stock_products,
    get_today_expenses,
    get_today_profit,
    backup_database,
    get_products
)
from PyQt6.QtCore import QTimer
from PyQt6.QtCore import Qt
from PyQt6.QtCore import QDateTime
from ui.purchase import PurchaseWindow
from ui.products import ProductWindow
from ui.billing import BillingWindow
from ui.sales_history import SalesHistoryWindow
from ui.customers import CustomerWindow
from ui.top_products import TopProductsWindow
from ui.best_customers import BestCustomersWindow
from ui.suppliers import SupplierWindow
from ui.purchase_history import PurchaseHistoryWindow
from ui.reports import ReportsWindow


class Dashboard(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Pesticide Shop Dashboard")
        self.resize(1200,800)
        self.setMinimumSize(1000,700)

        main_layout = QHBoxLayout()

        main_layout.setContentsMargins(0,0,0,0)
        main_layout.setSpacing(0)
        # =========================
# LEFT SIDEBAR
# =========================

        sidebar = QFrame()

        sidebar.setFixedWidth(230)

        sidebar.setStyleSheet("""
        QFrame{
background:#1B5E20;
}
""")

        sidebar_layout = QVBoxLayout()

        sidebar_layout.setContentsMargins(15,20,15,20)

        logo = QLabel("ABDULLAH\nHASEEB\nTRADERS")

        logo.setStyleSheet("""
color:white;
font-size:22px;
font-weight:bold;
""")

        sidebar_layout.addWidget(logo)
        self.btn_dashboard = QPushButton("🏠 Dashboard")
        self.btn_products = QPushButton("📦 Products")
        self.btn_billing = QPushButton("🧾 Billing")
        self.btn_purchase = QPushButton("💰 Purchase")
        self.btn_sales = QPushButton("📜 Sales History")
        self.btn_customers = QPushButton("👥 Customers")
        self.btn_suppliers = QPushButton("🚚 Suppliers")
        self.btn_reports = QPushButton("📊 Reports")
        self.btn_backup = QPushButton("💾 Backup")
        self.btn_logout = QPushButton("🚪 Logout")

        sidebar_buttons = [
    self.btn_dashboard,
    self.btn_products,
    self.btn_billing,
    self.btn_purchase,
    self.btn_sales,
    self.btn_customers,
    self.btn_suppliers,
    self.btn_reports,
    self.btn_backup,
    self.btn_logout,
]

        for btn in sidebar_buttons:
            btn.setMinimumHeight(45)
            btn.setStyleSheet("""
            QPushButton{
        background:transparent;
        color:white;
        text-align:left;
        padding-left:15px;
        border:none;
        font-size:14px;
        font-weight:bold;
    }

         QPushButton:hover{
        background:#2E7D32;
        border-radius:8px;
    }
    """)
            sidebar_layout.addWidget(btn)

        

        sidebar_layout.addStretch()

        sidebar.setLayout(sidebar_layout)
        self.btn_dashboard.clicked.connect(self.load_dashboard)
        self.btn_products.clicked.connect(self.open_products)
        self.btn_billing.clicked.connect(self.open_billing)
        self.btn_purchase.clicked.connect(self.open_purchase)
        self.btn_sales.clicked.connect(self.open_sales_history)
        self.btn_customers.clicked.connect(self.open_customers)
        self.btn_suppliers.clicked.connect(self.open_suppliers)
        self.btn_reports.clicked.connect(self.open_reports)
        self.btn_backup.clicked.connect(self.backup_db)
        self.btn_logout.clicked.connect(self.logout)
        content = QWidget()

        layout = QVBoxLayout()

        layout.setContentsMargins(20,20,20,20)

        layout.setSpacing(15)

        content.setLayout(layout)
        
        layout.setSpacing(15)
        layout.setContentsMargins(20,20,20,20)
         
        header_layout = QHBoxLayout()
       
        self.btn_dashboard.clicked.connect(self.load_dashboard)
        self.btn_products.clicked.connect(self.open_products)
        self.btn_billing.clicked.connect(self.open_billing)
        self.btn_purchase.clicked.connect(self.open_purchase)
        self.btn_customers.clicked.connect(self.open_customers)
        self.btn_suppliers.clicked.connect(self.open_suppliers)
        self.btn_reports.clicked.connect(self.open_reports)
        self.btn_backup.clicked.connect(self.backup_db)
        self.btn_logout.clicked.connect(self.logout)

# Logo
        logo = QLabel()
        pix = QPixmap("assets/logo.png")
        logo.setPixmap(pix.scaled(70, 70))

# Shop Name
        title = QLabel("ABDULLAH HASEEB TRADERS")
        title.setStyleSheet("""
        font-size:26px;
font-weight:bold;
color:#1B5E20;
""")

# Subtitle
        subtitle = QLabel("Pesticide Shop Management System")
        subtitle.setStyleSheet("""
font-size:13px;
color:gray;
""")

        title_layout = QVBoxLayout()
        title_layout.addWidget(title)
        title_layout.addWidget(subtitle)
       
        header_layout.addWidget(logo)
        header_layout.addLayout(title_layout)
        header_layout.addStretch()

        layout.addLayout(header_layout) 
        
    

        # -------- Labels --------
        sales_card, self.sales_label = self.create_card("Today's Sales")
 
        products_card, self.products_label = self.create_card("Total Products")

        stock_card, self.stock_label = self.create_card("Stock Value")

        profit_card, self.profit_label = self.create_card("Today's Profit")

        low_card, self.low_stock_label = self.create_card("Low Stock")

        out_card, self.out_stock_label = self.create_card("Out Of Stock")

        expense_card, self.expense_label = self.create_card("Today's Expenses")

        net_card, self.net_profit_label = self.create_card("Net Profit")
        cards = QGridLayout()

        cards.setHorizontalSpacing(15)
        cards.setVerticalSpacing(15)

        cards.addWidget(sales_card,0,0)
        cards.addWidget(products_card,0,1)
        cards.addWidget(stock_card,0,2)
        cards.addWidget(profit_card,0,3)

        cards.addWidget(low_card,1,0)
        cards.addWidget(out_card,1,1)
        cards.addWidget(expense_card,1,2)
        cards.addWidget(net_card,1,3)

        layout.addLayout(cards)

        # -------- Buttons --------
        self.product_btn = QPushButton("Product Management")
        self.billing_btn = QPushButton("Billing System")
        self.sales_btn = QPushButton("Sales History")
        self.customer_btn = QPushButton("Customers")
        self.top_btn = QPushButton("Top Products")
        self.customer_report_btn = QPushButton("Best Customers")
        self.backup_btn = QPushButton("Backup Database")
        self.refresh_btn = QPushButton("Refresh Dashboard")

        self.purchase_btn = QPushButton("Purchase Entry")
        self.supplier_btn = QPushButton("Suppliers")
        self.purchase_history_btn = QPushButton("Purchase History")
        self.report_btn = QPushButton("Reports")
        self.export_btn = QPushButton("Export CSV")
        buttons = QGridLayout()

        buttons.setHorizontalSpacing(12)
        buttons.setVerticalSpacing(12)

        buttons.addWidget(self.product_btn,0,0)
        buttons.addWidget(self.billing_btn,0,1)
        buttons.addWidget(self.sales_btn,0,2)
        buttons.addWidget(self.customer_btn,0,3)

        buttons.addWidget(self.purchase_btn,1,0)
        buttons.addWidget(self.purchase_history_btn,1,1)
        buttons.addWidget(self.supplier_btn,1,2)
        buttons.addWidget(self.top_btn,1,3)

        buttons.addWidget(self.customer_report_btn,2,0)
        buttons.addWidget(self.report_btn,2,1)
        buttons.addWidget(self.export_btn,2,2)
        buttons.addWidget(self.backup_btn,2,3)

        buttons.addWidget(self.refresh_btn,3,0,1,4)

        layout.addLayout(buttons)
       
        main_layout.addWidget(sidebar)

        main_layout.addWidget(content)

        self.setLayout(main_layout)
        self.user_label = QLabel("User : Admin")

        self.date_label = QLabel(
          QDateTime.currentDateTime().toString(
        "dd-MM-yyyy hh:mm AP"
    )
)

        self.user_label.setStyleSheet("""
font-size:12px;
color:gray;
""")

        self.date_label.setStyleSheet("""
font-size:12px;
color:gray;
""")

        header_layout.addWidget(self.user_label)
        header_layout.addWidget(self.date_label)
        self.timer = QTimer()

        self.timer.timeout.connect(self.update_clock)

        self.timer.start(1000)
        # -------- Events --------
        self.export_btn.clicked.connect(self.export_csv)
        self.product_btn.clicked.connect(self.open_products)
        self.billing_btn.clicked.connect(self.open_billing)
        self.sales_btn.clicked.connect(self.open_sales_history)
        self.customer_btn.clicked.connect(self.open_customers)
        self.top_btn.clicked.connect(self.open_top_products)
        self.customer_report_btn.clicked.connect(self.open_best_customers)
        self.backup_btn.clicked.connect(self.backup_db)
        self.refresh_btn.clicked.connect(self.load_dashboard)
        self.purchase_btn.clicked.connect(self.open_purchase)
        self.supplier_btn.clicked.connect(self.open_suppliers)
        self.purchase_history_btn.clicked.connect(self.open_purchase_history)
        self.report_btn.clicked.connect(self.open_reports)
        # ---------- Button Styling ----------
        buttons_list = [
           self.product_btn,
              self.billing_btn,
    self.sales_btn,
    self.customer_btn,
    self.purchase_btn,
    self.purchase_history_btn,
    self.supplier_btn,
    self.top_btn,
    self.customer_report_btn,
    self.report_btn,
    self.export_btn,
    self.backup_btn,
    self.refresh_btn,
]
        
       

        for btn in buttons_list:
          btn.setMinimumHeight(45)
          btn.setSizePolicy(
        QSizePolicy.Policy.Expanding,
        QSizePolicy.Policy.Fixed
    )

        btn.setStyleSheet("""
       QPushButton{
background:#2E7D32;
color:white;
font-size:14px;
font-weight:bold;
border-radius:10px;
padding:10px;
}

QPushButton:hover{
background:#388E3C;
}

QPushButton:pressed{
background:#1B5E20;
}
    """)
        
        
        self.load_dashboard()
    
    def create_card(self, title):

     frame = QFrame()
     frame.setMinimumHeight(140)
     frame.setStyleSheet("""
     QFrame{
        background:white;
        border:1px solid #DADADA;
        border-radius:15px;
    }

     QFrame:hover{
        border:2px solid #2E7D32;
    }
    """)

     layout = QVBoxLayout(frame)
     layout.setContentsMargins(18,18,18,18)
     layout.setSpacing(10)

    # Title
     title_label = QLabel(title)
     title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
     title_label.setStyleSheet("""
        color:#2E7D32;
        font-size:13px;
        font-weight:bold;
    """)

    # Value
     value = QLabel("0")
     value.setAlignment(Qt.AlignmentFlag.AlignCenter)
     value.setWordWrap(True)

     value.setStyleSheet("""
        color:#1565C0;
        font-size:16px;
        font-weight:bold;
    """)

     layout.addWidget(title_label)
     layout.addStretch()
     layout.addWidget(value)
     layout.addStretch()

     return frame, value    
    
    # ---------------- DASHBOARD ----------------

    def load_dashboard(self):
        self.sales_label.setText(f"Rs. {get_today_sales():,.0f}")
        self.products_label.setText(str(get_total_products()))
        self.stock_label.setText(f"Rs. {get_stock_value():,.0f}")
        self.profit_label.setText(f"Rs. {get_profit_report():,.0f}")

        self.low_stock_label.setText(str(len(get_low_stock_products())))

        self.out_stock_label.setText(str(len(get_out_of_stock_products())))

        self.expense_label.setText(f"Rs. {get_today_expenses():,.0f}")
        self.net_profit_label.setText(f"Rs. {get_today_profit():,.0f}")
        

        

    # ---------------- EXPORT CSV (FIX) ----------------

    def export_csv(self):

        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Export Stock Report",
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

    # ---------------- WINDOWS ----------------

    def open_products(self):
        self.product_window = ProductWindow()
        self.product_window.show()

    def open_billing(self):
        self.billing_window = BillingWindow()
        self.billing_window.show()

    def open_sales_history(self):
        self.sales_window = SalesHistoryWindow()
        self.sales_window.show()

    def open_customers(self):
        self.customer_window = CustomerWindow()
        self.customer_window.show()

    def open_top_products(self):
        self.top_window = TopProductsWindow()
        self.top_window.show()

    def open_best_customers(self):
        self.customer_report = BestCustomersWindow()
        self.customer_report.show()

    def open_purchase(self):
        self.purchase_window = PurchaseWindow()
        self.purchase_window.show()

    def open_suppliers(self):
        self.supplier_window = SupplierWindow()
        self.supplier_window.show()

    def open_purchase_history(self):
        self.purchase_history = PurchaseHistoryWindow()
        self.purchase_history.show()

    def open_reports(self):
        self.report_window = ReportsWindow()
        self.report_window.show()

    def backup_db(self):
        file = backup_database()
        self.backup_btn.setText("Backup Done")
        print("Backup saved:", file)

    def check_low_stock_alert(self):
        products = get_low_stock_products()
        return f"⚠ Low Stock Items: {len(products)}" if products else "Stock OK"
    def update_clock(self):
     self.date_label.setText(
        QDateTime.currentDateTime().toString(
            "dd-MM-yyyy hh:mm:ss AP"
        )
    )
    def logout(self):
     reply = QMessageBox.question(
        self,
        "Logout",
        "Are you sure you want to logout?",
        QMessageBox.StandardButton.Yes |
        QMessageBox.StandardButton.No
    )

     if reply == QMessageBox.StandardButton.Yes:
        self.close()

        from ui.login import LoginWindow

        self.login = LoginWindow()
        self.login.show()    