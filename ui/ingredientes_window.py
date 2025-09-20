from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QPushButton, QTableWidget, QTableWidgetItem,
    QHBoxLayout, QMessageBox, QDialog, QLabel, QLineEdit, QSpinBox,
    QDoubleSpinBox, QComboBox, QFormLayout, QListWidget, QListWidgetItem
)
from PyQt5.QtGui import QColor
from models import ingrediente_model
# from ui.ingrediente_form import IngredienteForm

class IngredientesWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Inventario de Ingredientes")
        self.resize(600, 400)

        layout = QVBoxLayout()

        # Tabla
        self.table = QTableWidget()
        layout.addWidget(self.table)

        # Botones
        btn_layout = QHBoxLayout()
        self.btn_agregar = QPushButton("Agregar Ingrediente")
        self.btn_editar = QPushButton("Editar")
        self.btn_eliminar = QPushButton("Eliminar")
        btn_layout.addWidget(self.btn_agregar)
        btn_layout.addWidget(self.btn_editar)
        btn_layout.addWidget(self.btn_eliminar)
        layout.addLayout(btn_layout)

        self.setLayout(layout)
        self.cargar_datos()

        # Eventos
        self.btn_agregar.clicked.connect(self.agregar_ingrediente)
        self.btn_editar.clicked.connect(self.editar_ingrediente)
        self.btn_eliminar.clicked.connect(self.eliminar_ingrediente)

    def cargar_datos(self):
        rows = ingrediente_model.listar_ingredientes()
        self.table.setRowCount(len(rows))
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels([
            "ID", "Nombre", "Cantidad", "Costo Unitario"
        ])

        for row, ing in enumerate(rows):
            id_, nombre, cantidad, costo = ing[0], ing[1], ing[3], ing[4]

            self.table.setItem(row, 0, QTableWidgetItem(str(id_)))
            self.table.setItem(row, 1, QTableWidgetItem(nombre))

            item_cantidad = QTableWidgetItem(str(cantidad))
            if cantidad < 0:
                item_cantidad.setBackground(QColor("red"))
                item_cantidad.setForeground(QColor("white"))
            self.table.setItem(row, 2, item_cantidad)

            self.table.setItem(row, 3, QTableWidgetItem(str(costo)))

    def agregar_ingrediente(self):
        dialog = PostreDialog()
        if dialog.exec_():
            nombre, descripcion, costo, cantidad = dialog.get_data()
            # Guardar ingrediente
            ingrediente_model.crear_ingrediente(nombre, descripcion, costo, cantidad)
            ingrediente = ingrediente_model.listar_ingredientes()
            ingrediente_id = ingrediente[-1][0]  # último insertado
            self.cargar_datos()

    def editar_ingrediente(self):
        selected = self.table.currentRow()
        if selected < 0:
            QMessageBox.warning(self, "Error", "Selecciona un postre para editar.")
            return
        
        ingrediente_id = int(self.table.item(selected, 0).text())
        nombre_actual = self.table.item(selected, 1).text()
        descripcion_actual = self.table.item(selected, 2).text()
        costo_actual = float(self.table.item(selected, 3).text())
        cantidad_actual = int(self.table.item(selected, 4).text())

        dialog = IngredienteDialog(ingrediente_id=ingrediente_id, nombre=nombre_actual, descripcion=descripcion_actual, costo=costo_actual, cantidad=cantidad_actual)
        if dialog.exec_():
            nombre, descripcion, costo, cantidad = dialog.get_data()
            ingrediente_model.editar_ingrediente(ingrediente_id, nombre, descripcion, costo, cantidad)
            self.cargar_datos()

    def eliminar_ingrediente(self):
        selected = self.table.currentRow()
        if selected < 0:
            QMessageBox.warning(self, "Error", "Selecciona un ingrediente")
            return
        id_ = int(self.table.item(selected, 0).text())
        ingrediente_model.eliminar_ingrediente(id_)
        self.cargar_datos()

class IngredienteDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Agregar Ingrediente")
        self.resize(400, 300)

        layout = QVBoxLayout()

        # Formulario
        form = QFormLayout()
        self.input_nombre = QLineEdit()
        self.input_descripcion = QLineEdit()
        self.input_costo = QDoubleSpinBox()
        self.input_costo.setMaximum(1000000)
        self.input_cantidad = QSpinBox()
        self.input_cantidad.setMinimum(1)
        self.input_cantidad.setMaximum(10000)
        form.addRow("Nombre:", self.input_nombre)
        form.addRow("Descripción:", self.input_descripcion)
        form.addRow("Costo:", self.input_costo)
        form.addRow("Cantidad:", self.input_cantidad)
        layout.addLayout(form)

        # Botones
        self.btn_guardar = QPushButton("Guardar")
        self.btn_guardar.clicked.connect(self.accept)
        layout.addWidget(self.btn_guardar)

        self.setLayout(layout)

    def get_data(self):
        nombre = self.input_nombre.text()
        descripcion = self.input_descripcion.text()
        costo = self.input_costo.value()
        cantidad = self.input_cantidad.value()
        return nombre, descripcion, costo, cantidad
