from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout

class ReportesWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Reportes")
        self.setGeometry(100, 100, 400, 200)

        layout = QVBoxLayout()

        self.label = QLabel("Aquí irán los reportes de ventas.")
        layout.addWidget(self.label)

        self.setLayout(layout)
