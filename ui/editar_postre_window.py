# ui/editar_postre_window.py
from PyQt5.QtWidgets import (
    QWidget,
    QDialog,
    QVBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QSpinBox
)
import models.postre_model as postre_model
import models.ingrediente_model as ingrediente_model

class EditarPostreWindow(QDialog):
    def __init__(self, postre_id, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Editar Postre")
        self.postre_id = postre_id
        self.layout = QVBoxLayout()
        self.setLayout(self.layout)

        # Cargar postre
        postre, ingredientes = postre_model.obtener_postre_con_ingredientes(postre_id)

        # Inputs básicos
        self.nombre = QLineEdit(postre[1])
        self.descripcion = QLineEdit(postre[2])
        self.precio = QLineEdit(str(postre[3]))
        self.cantidad = QLineEdit(str(postre[4]))

        self.layout.addWidget(QLabel("Nombre:"))
        self.layout.addWidget(self.nombre)
        self.layout.addWidget(QLabel("Descripción:"))
        self.layout.addWidget(self.descripcion)
        self.layout.addWidget(QLabel("Precio:"))
        self.layout.addWidget(self.precio)
        self.layout.addWidget(QLabel("Cantidad:"))
        self.layout.addWidget(self.cantidad)

        # Ingredientes disponibles
        self.tabla = QTableWidget()
        self.tabla.setColumnCount(3)
        self.tabla.setHorizontalHeaderLabels(["Ingrediente", "Disponible", "Cantidad"])
        all_ings = ingrediente_model.listar_ingredientes()

        self.tabla.setRowCount(len(all_ings))
        for row, ing in enumerate(all_ings):
            id_ = ing[0]
            nombre_ing = ing[1]
            cantidad = ing[3]   # cantidad disponible
            costo = ing[4]   # si lo necesitas

            self.tabla.setItem(row, 0, QTableWidgetItem(nombre_ing))
            self.tabla.setItem(row, 1, QTableWidgetItem(str(cantidad)))

            spin = QSpinBox()
            spin.setMaximum(max(0, int(cantidad)))

            # Preseleccionar si el postre ya usa este ingrediente
            for ing_p in ingredientes:
                if ing_p[0] == id_:
                    spin.setValue(int(ing_p[2])) 
            self.tabla.setCellWidget(row, 2, spin)

        self.layout.addWidget(QLabel("Ingredientes:"))
        self.layout.addWidget(self.tabla)

        # Botón guardar
        btn_guardar = QPushButton("Guardar cambios")
        btn_guardar.clicked.connect(self.guardar_cambios)
        self.layout.addWidget(btn_guardar)

    def guardar_cambios(self):
        nombre = self.nombre.text()
        descripcion = self.descripcion.text()
        precio = float(self.precio.text())
        cantidad = int(self.cantidad.text())

        ingredientes = []
        all_ings = ingrediente_model.listar_ingredientes()
        for row, ing in enumerate(all_ings):
            spin = self.tabla.cellWidget(row, 2)
            if spin.value() > 0:
                ingredientes.append((ing[0], spin.value()))

        postre_model.actualizar_postre(
            self.postre_id, nombre, descripcion, precio, cantidad, ingredientes
        )

        # 🔹 Validación de stock negativo
        negativos = postre_model.verificar_stock_negativo()
        if negativos:
            msg = "Algunos ingredientes han quedado con stock negativo:\n\n"
            for nombre, cant in negativos:
                msg += f"- {nombre}: {cant}\n"
            QMessageBox.warning(self, "Stock insuficiente", msg)

        self.accept()
