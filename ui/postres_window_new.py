from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem,
    QPushButton, QDialog, QFormLayout, QLineEdit, QSpinBox, QListWidget,
    QListWidgetItem, QHBoxLayout
)
from PyQt5.QtCore import Qt
from models.postre_model import PostreModel
from models.ingrediente_model import IngredienteModel 

class PostresWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.postre_model = PostreModel()
        self.ingrediente_model = IngredienteModel()
        self.setWindowTitle("Gestión de Postres")

        layout = QVBoxLayout(self)

        # Tabla
        self.table = QTableWidget(0, 5)
        self.table.setHorizontalHeaderLabels(["ID", "Nombre", "Cantidad", "Costo Total", "Ingredientes"])
        self.table.setColumnHidden(0, True)  # Ocultar ID
        layout.addWidget(self.table)

        # Botones
        btn_layout = QHBoxLayout()
        btn_crear = QPushButton("Nuevo Postre")
        btn_editar = QPushButton("Editar Seleccionado")
        btn_layout.addWidget(btn_crear)
        btn_layout.addWidget(btn_editar)
        layout.addLayout(btn_layout)

        btn_crear.clicked.connect(self.crear_postre)
        btn_editar.clicked.connect(self.editar_postre)

        self.load_data()

    def load_data(self):
        self.table.setRowCount(0)
        postres = self.postre_model.get_all_with_ingredients()  # [{'id':..,'nombre':..,'cantidad':..,'costo_total':..,'ingredientes':..}, ...]
        for postre in postres:
            row = self.table.rowCount()
            self.table.insertRow(row)

            id_item = QTableWidgetItem(str(postre["id"]))
            id_item.setFlags(Qt.ItemIsSelectable | Qt.ItemIsEnabled)
            self.table.setItem(row, 0, id_item)

            self.table.setItem(row, 1, QTableWidgetItem(postre["nombre"]))
            self.table.setItem(row, 2, QTableWidgetItem(str(postre["cantidad"])))
            self.table.setItem(row, 3, QTableWidgetItem(f"{postre['costo_total']:.2f}"))
            self.table.setItem(row, 4, QTableWidgetItem(", ".join([f"{ing['nombre']} x{ing['cantidad']}" for ing in postre["ingredientes"]])))

    def crear_postre(self):
        dialog = PostreDialog()
        if dialog.exec_():
            self.load_data()

    def editar_postre(self):
        row = self.table.currentRow()
        if row < 0:
            return
        id_ = int(self.table.item(row, 0).text())
        postre = self.postre_model.get_by_id(id_)
        dialog = PostreDialog(id_=id_, nombre=postre["nombre"], cantidad=postre["cantidad"], ingredientes=postre["ingredientes"])
        if dialog.exec_():
            self.load_data()

# ================================================
# Dialogo Crear/Editar Postre
# ================================================
class PostreDialog(QDialog):
    def __init__(self, id_=None, nombre="", cantidad=0, ingredientes=[]):
        super().__init__()
        self.postre_model = PostreModel()
        self.ingrediente_model = IngredienteModel()
        self.id_ = id_
        self.setWindowTitle("Editar Postre" if id_ else "Nuevo Postre")

        layout = QFormLayout(self)
        self.input_nombre = QLineEdit(nombre)
        self.input_cantidad = QSpinBox()
        self.input_cantidad.setMaximum(9999)
        self.input_cantidad.setValue(cantidad)

        self.lista_ingredientes = QListWidget()
        all_ings = self.ingrediente_model.get_all()
        for ing in all_ings:
            item = QListWidgetItem(f"{ing['nombre']} (Stock: {ing['cantidad']}, Costo: {ing['costo_unitario']:.2f})")
            item.setData(Qt.UserRole, ing["id"])
            if any(i["id"]==ing["id"] for i in ingredientes):
                item.setSelected(True)
            self.lista_ingredientes.addItem(item)

        layout.addRow("Nombre:", self.input_nombre)
        layout.addRow("Cantidad:", self.input_cantidad)
        layout.addRow("Ingredientes:", self.lista_ingredientes)

        btn_save = QPushButton("Guardar")
        layout.addWidget(btn_save)
        btn_save.clicked.connect(self.save)

    def save(self):
        nombre = self.input_nombre.text()
        cantidad = self.input_cantidad.value()
        ingredientes = [item.data(Qt.UserRole) for item in self.lista_ingredientes.selectedItems()]

        if self.id_:
            self.postre_model.update(self.id_, nombre, cantidad, ingredientes)
        else:
            self.postre_model.create(nombre, cantidad, ingredientes)
        self.accept()
