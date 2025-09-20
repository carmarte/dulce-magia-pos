from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QPushButton, QTableWidget, QTableWidgetItem,
    QHBoxLayout, QMessageBox, QDialog, QLabel, QLineEdit, QSpinBox,
    QDoubleSpinBox, QComboBox, QFormLayout, QListWidget, QListWidgetItem,
    QDialogButtonBox
)
from models import postre_model, ingrediente_model
from ui.editar_postre_window import EditarPostreWindow

class PostresWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Inventario de Postres")
        self.resize(700, 400)

        layout = QVBoxLayout()

        # table de Postres
        self.table = QTableWidget()
        layout.addWidget(self.table)

        # Botones
        btn_layout = QHBoxLayout()
        self.btn_agregar = QPushButton("Agregar Postre")
        self.btn_editar = QPushButton("Editar")
        self.btn_eliminar = QPushButton("Eliminar")
        btn_layout.addWidget(self.btn_agregar)
        btn_layout.addWidget(self.btn_editar)
        btn_layout.addWidget(self.btn_eliminar)
        layout.addLayout(btn_layout)

        self.setLayout(layout)
        self.cargar_datos()

        # Eventos
        self.btn_agregar.clicked.connect(self.agregar_postre)
        self.btn_eliminar.clicked.connect(self.eliminar_postre)

    def cargar_datos(self):
        rows = postre_model.listar_postres_con_ingredientes()
        self.table.setRowCount(len(rows))
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels([
            "ID", "Nombre", "Descripción", "Precio", "Cantidad", "Ingredientes", "Acciones"
        ])

        for row, postre in enumerate(rows):
            id_, nombre, descripcion, precio, cantidad, ingredientes_str = postre

            self.table.setItem(row, 0, QTableWidgetItem(str(id_)))
            self.table.setItem(row, 1, QTableWidgetItem(nombre))
            self.table.setItem(row, 2, QTableWidgetItem(descripcion))
            self.table.setItem(row, 3, QTableWidgetItem(str(precio)))
            self.table.setItem(row, 4, QTableWidgetItem(str(cantidad)))
            self.table.setItem(row, 5, QTableWidgetItem(ingredientes_str))

            # Botón Editar
            btn_editar = QPushButton("Editar")
            btn_editar.clicked.connect(lambda _, pid=id_: self.editar_postre(pid))
            self.table.setCellWidget(row, 6, btn_editar)

    # def cargar_datos(self):
    #     # rows = postre_model.listar_postres()
    #     # self.table.setRowCount(len(rows))
    #     # self.table.setColumnCount(4)
    #     # self.table.setHorizontalHeaderLabels(["ID", "Nombre", "Descripción", "Precio"])

    #     # for row_idx, row in enumerate(rows):
    #     #     for col_idx, value in enumerate(row):
    #     #         self.table.setItem(row_idx, col_idx, QTableWidgetItem(str(value)))
    #      # self.table.setRowCount(len(rows))
    #     # self.table.setColumnCount(6)
    #     # self.table.setHorizontalHeaderLabels([
    #     #     "ID", "Nombre", "Descripción", "Precio", "Cantidad", "Ingredientes"
    #     # ])

    #     # for row_idx, row in enumerate(rows):
    #     #     for col_idx, value in enumerate(row):
    #     #         self.table.setItem(row_idx, col_idx, QTableWidgetItem(str(value) if value else ""))
    #     rows = postre_model.obtener_postre_con_ingredientes()
    #     self.table.setRowCount(len(rows))
    #     self.table.setColumnCount(6)
    #     self.table.setHorizontalHeaderLabels([
    #         "ID", "Nombre", "Descripción", "Precio", "Cantidad", "Ingredientes"
    #     ])

    #     for row, postre in enumerate(rows):
    #         id_, nombre, descripcion, precio, cantidad, ingredientes_str = postre

    #         self.table.setItem(row, 0, QTableWidgetItem(id_))
    #         self.table.setItem(row, 1, QTableWidgetItem(nombre))
    #         self.table.setItem(row, 2, QTableWidgetItem(descripcion))
    #         self.table.setItem(row, 3, QTableWidgetItem(str(precio)))
    #         self.table.setItem(row, 4, QTableWidgetItem(str(cantidad)))
    #         self.table.setItem(row, 5, QTableWidgetItem(ingredientes_str))

    #         # Botón Editar
    #         btn_editar = QPushButton("Editar")
    #         btn_editar.clicked.connect(lambda _, pid=id_: self.editar_postre(pid))
    #         self.table.setCellWidget(row, 5, btn_editar)

    #         # Botón Eliminar (si ya lo tienes, se mantiene)
    #         btn_eliminar = QPushButton("Eliminar")
    #         btn_eliminar.clicked.connect(lambda _, pid=id_: self.eliminar_postre(pid))
    #         self.table.setCellWidget(row, 6, btn_eliminar)
            
    def agregar_postre(self):
        dialog = PostreDialog()
        if dialog.exec_():
            nombre, descripcion, precio, cantidad, ingredientes = dialog.get_data()
            # Guardar Postre
            postre_model.crear_postre(nombre, descripcion, precio, cantidad)
            postres = postre_model.listar_postres()
            postre_id = postres[-1][0]  # último insertado
            # Guardar ingredientes
            for ing_id, cantidad in ingredientes:
                postre_model.agregar_ingrediente_a_postre(postre_id, ing_id, cantidad)
            self.cargar_datos()

    def editar_postre(self, postre_id):
        ventana = EditarPostreWindow(postre_id, self)
        if ventana.exec_():  # Si el usuario guarda cambios
            self.cargar_datos()  # refresca la table
        # selected = self.table.currentRow()
        # if selected < 0:
        #     QMessageBox.warning(self, "Error", "Selecciona un postre para editar.")
        #     return
        
        # # Abre la ventana de edición
        # postre_id = int(self.table.item(selected, 0).text())
        # dialog = EditarPostreWindow(postre_id)
        # if dialog.exec_():
        #     self.cargar_datos()

        # postre_id = int(self.table.item(selected, 0).text())
        # nombre_actual = self.table.item(selected, 1).text()
        # descripcion_actual = self.table.item(selected, 2).text()
        # precio_actual = float(self.table.item(selected, 3).text())
        # cantidad_actual = int(self.table.item(selected, 4).text())

        # dialog = PostreDialog(postre_id=postre_id, nombre=nombre_actual, descripcion=descripcion_actual, precio=precio_actual)
        # if dialog.exec_():
        #     nombre, descripcion, precio, cantidad, ingredientes = dialog.get_data()
        #     postre_model.editar_postre(postre_id, nombre, descripcion, precio)
        #     # Aquí podrías necesitar lógica para actualizar los ingredientes del postre
        #     # Por simplicidad, este ejemplo solo actualiza los datos del postre.
        #     # Para actualizar los ingredientes, tendrías que borrar los existentes y añadir los nuevos.
        #     self.cargar_datos()

    def eliminar_postre(self):
        selected = self.table.currentRow()
        if selected < 0:
            QMessageBox.warning(self, "Error", "Selecciona un postre")
            return
        id_ = int(self.table.item(selected, 0).text())
        postre_model.eliminar_postre(id_)
        self.cargar_datos()

class PostreDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Agregar Postre")
        self.resize(400, 300)

        layout = QVBoxLayout()

        # Formulario Postre
        form = QFormLayout()
        self.input_nombre = QLineEdit()
        self.input_descripcion = QLineEdit()
        self.input_precio = QDoubleSpinBox()
        self.input_precio.setMaximum(1000000)
        self.input_cantidad_postre = QSpinBox()
        self.input_cantidad_postre.setMinimum(1)
        self.input_cantidad_postre.setMaximum(10000)
        form.addRow("Nombre:", self.input_nombre)
        form.addRow("Descripción:", self.input_descripcion)
        form.addRow("Precio:", self.input_precio)
        form.addRow("Cantidad:", self.input_cantidad_postre)
        layout.addLayout(form)

        # Ingredientes
        layout.addWidget(QLabel("Ingredientes:"))
        self.ingredientes_list = QListWidget()

        ingredientes = ingrediente_model.listar_ingredientes()
        for ing in ingredientes:
            item = QListWidgetItem(f"{ing[1]} (Stock: {ing[4]})")
            item.setData(1, ing[0])  # id
            self.ingredientes_list.addItem(item)

        layout.addWidget(self.ingredientes_list)

        # Cantidad
        self.input_cantidad = QSpinBox()
        self.input_cantidad.setMaximum(1000)
        form.addRow("Cantidad seleccionada:", self.input_cantidad)

        # Botones
        self.btn_guardar = QPushButton("Guardar")
        self.btn_guardar.clicked.connect(self.accept)
        layout.addWidget(self.btn_guardar)

        self.setLayout(layout)

    def get_data(self):
        nombre = self.input_nombre.text()
        descripcion = self.input_descripcion.text()
        precio = self.input_precio.value()
        cantidad = self.input_cantidad.value()

        ingredientes = []
        for item in self.ingredientes_list.selectedItems():
            ing_id = item.data(1)
            cantidad = self.input_cantidad.value()
            ingredientes.append((ing_id, cantidad))

        return nombre, descripcion, precio, cantidad, ingredientes
