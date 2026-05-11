import sys
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLabel, QTableWidget, QTableWidgetItem, 
                             QHeaderView, QFrame)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QColor

class DashboardCard(QFrame):
    """Thẻ hiển thị chỉ số KPI cho Leader"""
    def __init__(self, title, value, color="#4f46e5"):
        super().__init__()
        self.setStyleSheet(f"""
            background-color: white;
            border-radius: 10px;
            border: 1px solid #e2e8f0;
        """)
        layout = QVBoxLayout()
        
        title_label = QLabel(title)
        title_label.setStyleSheet("color: #64748b; font-size: 14px; border: none;")
        
        value_label = QLabel(value)
        value_label.setStyleSheet(f"color: {color}; font-size: 24px; font-weight: bold; border: none;")
        
        layout.addWidget(title_label)
        layout.addWidget(value_label)
        self.setLayout(layout)

class MplCanvas(FigureCanvas):
    """Canvas để vẽ biểu đồ Matplotlib"""
    def __init__(self, parent=None, width=5, height=4, dpi=100):
        fig, self.ax = plt.subplots(figsize=(width, height), dpi=dpi)
        super(MplCanvas, self).__init__(fig)
        self.plot()

    def plot(self):
        days = ['T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'CN']
        spend = [400, 300, 500, 700, 600, 800, 900]
        revenue = [1200, 1000, 1800, 2500, 2200, 3200, 3800]
        
        self.ax.plot(days, spend, label='Chi tiêu ($)', color='#6366f1', marker='o', linewidth=2)
        self.ax.plot(days, revenue, label='Doanh thu ($)', color='#10b981', marker='o', linewidth=2)
        self.ax.set_title('Xu hướng Quảng cáo hàng tuần', fontsize=10, pad=10)
        self.ax.legend()
        self.ax.grid(True, linestyle='--', alpha=0.6)
        plt.tight_layout()

class AdsDashboard(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Facebook Ads Performance Dashboard")
        self.setGeometry(100, 100, 1100, 800)
        self.setStyleSheet("background-color: #f8fafc;")

        # Widget chính
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        main_layout = QVBoxLayout(main_widget)
        main_layout.setContentsMargins(30, 30, 30, 30)
        main_layout.setSpacing(20)

        # 1. Header
        header = QLabel("Facebook Ads Dashboard - E-commerce Report")
        header.setFont(QFont("Arial", 20, QFont.Bold))
        header.setStyleSheet("color: #1e293b;")
        main_layout.addWidget(header)

        # 2. KPI Cards Row (Cho Leader)
        kpi_layout = QHBoxLayout()
        kpi_layout.addWidget(DashboardCard("Tổng Chi Tiêu", "$12,450"))
        kpi_layout.addWidget(DashboardCard("Tổng Doanh Thu", "$48,900", "#10b981"))
        kpi_layout.addWidget(DashboardCard("ROAS Trung Bình", "3.92x", "#8b5cf6"))
        kpi_layout.addWidget(DashboardCard("CPA", "$15.20", "#f43f5e"))
        main_layout.addLayout(kpi_layout)

        # 3. Biểu đồ (Cho cả hai)
        self.canvas = MplCanvas(self, width=5, height=3, dpi=100)
        main_layout.addWidget(self.canvas)

        # 4. Bảng chi tiết chiến dịch (Cho Marketer)
        table_label = QLabel("Chi tiết chiến dịch")
        table_label.setFont(QFont("Arial", 12, QFont.Bold))
        main_layout.addWidget(table_label)

        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["Chiến dịch", "Trạng thái", "Chi tiêu", "Doanh thu", "ROAS"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setStyleSheet("""
            QTableWidget { background-color: white; border-radius: 8px; gridline-color: #f1f5f9; }
            QHeaderView::section { background-color: #f8fafc; padding: 10px; font-weight: bold; border: none; }
        """)
        
        # Thêm dữ liệu mẫu
        data = [
            ("Summer Sale 2024", "Active", "$4,200", "$17,640", "4.2x"),
            ("Retargeting Ads", "Active", "$1,800", "$9,180", "5.1x"),
            ("Prospecting - New", "Paused", "$3,500", "$7,350", "2.1x"),
            ("Flash Sale", "Active", "$2,950", "$10,030", "3.4x")
        ]
        
        self.table.setRowCount(len(data))
        for row, (name, status, spend, rev, roas) in enumerate(data):
            self.table.setItem(row, 0, QTableWidgetItem(name))
            self.table.setItem(row, 1, QTableWidgetItem(status))
            self.table.setItem(row, 2, QTableWidgetItem(spend))
            self.table.setItem(row, 3, QTableWidgetItem(rev))
            self.table.setItem(row, 4, QTableWidgetItem(roas))

        main_layout.addWidget(self.table)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = AdsDashboard()
    window.show()
    sys.exit(app.exec_())