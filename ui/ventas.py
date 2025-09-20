from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton, QTableWidget

class VentasWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Ventas")
        self.setGeometry(100, 100, 500, 300)

        layout = QVBoxLayout()

        self.label_scan = QLabel("Escanear código:")
        self.input_scan = QLineEdit()

        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["ID", "Producto", "Cantidad", "Subtotal"])

        self.btn_confirm = QPushButton("Confirmar Venta")
        self.btn_cancel = QPushButton("Cancelar")

        layout.addWidget(self.label_scan)
        layout.addWidget(self.input_scan)
        layout.addWidget(self.table)
        layout.addWidget(self.btn_confirm)
        layout.addWidget(self.btn_cancel)

        self.setLayout(layout)
