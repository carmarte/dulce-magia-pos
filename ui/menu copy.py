from PyQt5.QtWidgets import(
    QWidget,
    QPushButton,
    QVBoxLayout,
    QMessageBox
)

class MenuWindow(QWidget):
    def __init__(self, open_inventario, open_ventas, open_reportes):
        super().__init__()
        self.setWindowTitle("Menú Principal")
        self.setGeometry(100, 100, 300, 200)

        layout = QVBoxLayout()

        self.btn_inventario = QPushButton("Inventario")
        self.btn_inventario.clicked.connect(open_inventario)

        self.btn_ventas = QPushButton("Ventas")
        self.btn_ventas.clicked.connect(open_ventas)

        self.btn_reportes = QPushButton("Reportes")
        self.btn_reportes.clicked.connect(open_reportes)

        self.btn_close = QPushButton("Cerrar")
        self.btn_close.clicked.connect(self.cerrar_app)

        layout.addWidget(self.btn_inventario)
        layout.addWidget(self.btn_ventas)
        layout.addWidget(self.btn_reportes)
        layout.addWidget(self.btn_close)

        self.setLayout(layout)

    def cerrar_app(self):
        reply = QMessageBox.question(
            self, 'Confirmar', '¿Seguro que quieres salir?',
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            self.close()
