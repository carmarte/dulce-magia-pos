import random
from PyQt5.QtWidgets import (
    QDialog, QVBoxLayout, QFormLayout, QLabel,
    QLineEdit, QPushButton, QHBoxLayout
)
import barcode
from barcode.writer import ImageWriter
from models.ingrediente_model import crear_ingrediente

class IngredienteForm(QDialog):
    def __init__(self, parent=None, ingrediente=None):
        super().__init__(parent)
        self.setWindowTitle("Formulario de ingredientes")
        self.setGeometry(150, 150, 400, 300)

        self.ingrediente = ingrediente  # Si viene un ingredientes, estamos editando
        
        layout = QVBoxLayout()

        # Formulario
        form_layout = QFormLayout()
        self.input_nombre = QLineEdit()
        self.input_precio = QLineEdit()
        self.input_cantidad = QLineEdit()
        self.input_codigo = QLineEdit()

        form_layout.addRow(QLabel("Nombre:"), self.input_nombre)
        form_layout.addRow(QLabel("Precio:"), self.input_precio)
        form_layout.addRow(QLabel("Cantidad:"), self.input_cantidad)
        form_layout.addRow(QLabel("Código:"), self.input_codigo)

        layout.addLayout(form_layout)

        # Botón para regenerar código de barras
        self.btn_generar_codigo = QPushButton("Generar Código")
        self.btn_generar_codigo.clicked.connect(self.generar_codigo)
        layout.addWidget(self.btn_generar_codigo)

        # Botones guardar/cancelar
        btn_layout = QHBoxLayout()
        self.btn_guardar = QPushButton("Guardar")
        self.btn_guardar.clicked.connect(self.guardar_ingredientes)
        self.btn_cancelar = QPushButton("Cancelar")
        self.btn_cancelar.clicked.connect(self.reject)  # Cierra ventana
        btn_layout.addWidget(self.btn_guardar)
        btn_layout.addWidget(self.btn_cancelar)

        layout.addLayout(btn_layout)
        self.setLayout(layout)

        # Si es edición, rellenamos datos
        if self.ingrediente:
            self.input_nombre.setText(self.ingrediente.get("nombre", ""))
            self.input_precio.setText(str(self.ingrediente.get("precio", "")))
            self.input_cantidad.setText(str(self.ingrediente.get("cantidad", "")))
            self.input_codigo.setText(self.ingrediente.get("codigo", ""))
        else:
            # Si es nuevo, generamos un código automáticamente
            self.generar_codigo()

    def generar_codigo(self):
        """Genera un código de barras único y lo muestra en el input."""
        codigo = str(random.randint(100000000000, 999999999999))  # 12 dígitos
        self.input_codigo.setText(codigo)

        # Generar imagen PNG del código de barras
        ean = barcode.get("ean13", codigo[:12], writer=ImageWriter())
        filename = f"./codigo_de_barras/codigo_{codigo}"
        ean.save(filename)
        print(f"Código de barras generado: {filename}.png")

    def guardar_ingredientes(self):
        nombre = self.input_nombre.text()
        precio = float(self.input_precio.text() or 0)
        cantidad = int(self.input_cantidad.text() or 0)
        codigo = self.input_codigo.text()

        # Guardar en la BD
        crear_ingrediente(nombre, precio, cantidad, codigo)
        print(f"ingredientes {nombre} guardado en la base de datos")

        self.accept()  # cierra ventana modal
