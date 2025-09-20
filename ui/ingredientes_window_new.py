from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem,
    QPushButton, QDialog, QFormLayout, QLineEdit, QSpinBox, QDoubleSpinBox, QHBoxLayout
)
from PyQt5.QtCore import Qt
from models.ingrediente_model import IngredienteModel

class IngredientesWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.ingrediente_model = IngredienteModel()
        self.setWindowTitle("Gestión de Ingredientes")

        layout = QVBoxLayout(self)

        # Tabla
        self.table = QTableWidget(0, 5)
        self.table.setHorizontalHeaderLabels(["ID", "Nombre", "Cantidad", "Costo Unitario", "Costo Total"])
        self.table.setColumnHidden(0, True)  # Ocultar ID
        layout.addWidget(self.table)

        # Botones
        btn_layout = QHBoxLayout()
        btn_crear = QPushButton("Nuevo Ingrediente")
        btn_editar = QPushButton("Editar Seleccionado")
        btn_layout.addWidget(btn_crear)
        btn_layout.addWidget(btn_editar)
        layout.addLayout(btn_layout)

        btn_crear.clicked.connect(self.crear_ingrediente)
        btn_editar.clicked.connect(self.editar_ingrediente)

        self.load_data()

    def load_data(self):
        self.table.setRowCount(0)
        ingredientes = self.ingrediente_model.get_all()  # [{'id':..,'nombre':..,'cantidad':..,'costo_unitario':..}, ...]
        for ing in ingredientes:
            row = self.table.rowCount()
            self.table.insertRow(row)

            id_item = QTableWidgetItem(str(ing["id"]))
            id_item.setFlags(Qt.ItemIsSelectable | Qt.ItemIsEnabled)
            self.table.setItem(row, 0, id_item)

            self.table.setItem(row, 1, QTableWidgetItem(ing["nombre"]))
            self.table.setItem(row, 2, QTableWidgetItem(str(ing["cantidad"])))
            self.table.setItem(row, 3, QTableWidgetItem(f"{ing['costo_unitario']:.2f}"))

            costo_total = ing["cantidad"] * ing["costo_unitario"]
            costo_total_item = QTableWidgetItem(f"{costo_total:.2f}")
            if ing["cantidad"] < 0:
                costo_total_item.setBackground(Qt.red)
            self.table.setItem(row, 4, costo_total_item)

    def crear_ingrediente(self):
        dialog = IngredienteDialog()
        if dialog.exec_():
            self.load_data()

    def editar_ingrediente(self):
        row = self.table.currentRow()
        if row < 0:
            return
        id_ = int(self.table.item(row, 0).text())
        ing = self.ingrediente_model.get_by_id(id_)
        dialog = IngredienteDialog(id_=id_, nombre=ing["nombre"], cantidad=ing["cantidad"], costo_unitario=ing["costo_unitario"])
        if dialog.exec_():
            self.load_data()

# ================================================
# Dialogo Crear/Editar Ingrediente
# ================================================
class IngredienteDialog(QDialog):
    def __init__(self, id_=None, nombre="", cantidad=0, costo_unitario=0.0):
        super().__init__()
        self.ingrediente_model = IngredienteModel()
        self.id_ = id_
        self.setWindowTitle("Editar Ingrediente" if id_ else "Nuevo Ingrediente")

        layout = QFormLayout(self)
        self.input_nombre = QLineEdit(nombre)
        self.input_cantidad = QSpinBox()
        self.input_cantidad.setMaximum(99999)
        self.input_cantidad.setValue(cantidad)

        self.input_costo = QDoubleSpinBox()
        self.input_costo.setMaximum(99999.99)
        self.input_costo.setDecimals(2)
        self.input_costo.setValue(costo_unitario)

        layout.addRow("Nombre:", self.input_nombre)
        layout.addRow("Cantidad:", self.input_cantidad)
        layout.addRow("Costo Unitario:", self.input_costo)

        btn_save = QPushButton("Guardar")
        layout.addWidget(btn_save)
        btn_save.clicked.connect(self.save)

    def save(self):
        nombre = self.input_nombre.text()
        cantidad = self.input_cantidad.value()
        costo_unitario = self.input_costo.value()

        if self.id_:
            self.ingrediente_model.update(self.id_, nombre, cantidad, costo_unitario)
        else:
            self.ingrediente_model.create(nombre, cantidad, costo_unitario)
        self.accept()
