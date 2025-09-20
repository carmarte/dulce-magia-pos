from PyQt5.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QMessageBox
)
from ui.product_form import ProductForm
from models.product_model import listar_productos

class InventarioWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Inventario")
        self.setGeometry(100, 100, 600, 400)

        layout = QVBoxLayout()

        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["ID", "Producto", "cantidad", "Precio"])

        self.btn_add = QPushButton("Agregar Producto")
        self.btn_edit = QPushButton("Editar Producto")
        self.btn_delete = QPushButton("Eliminar Producto")
        self.btn_ver_ingredientes = QPushButton("Ver Ingredientes")
        self.btn_ver_postres = QPushButton("Ver Postres")

        self.btn_add.clicked.connect(self.agregar_producto)
        self.btn_edit.clicked.connect(self.editar_producto)
        self.btn_delete.clicked.connect(self.eliminar_producto)
        self.btn_ver_ingredientes.clicked.connect(self.ver_ingredientes)
        self.btn_ver_postres.clicked.connect(self.ver_postres)

        self.btn_close = QPushButton("Cerrar")
        self.btn_close.clicked.connect(self.cerrar_app)

        layout.addWidget(self.table)
        layout.addWidget(self.btn_add)
        layout.addWidget(self.btn_edit)
        layout.addWidget(self.btn_delete)
        layout.addWidget(self.btn_close)
        layout.addWidget(self.btn_ver_ingredientes)
        layout.addWidget(self.btn_ver_postres)

        self.setLayout(layout)

        self.cargar_productos()

    def cargar_productos(self):
        productos = listar_productos()
        self.table.setRowCount(len(productos))
        for i, p in enumerate(productos):
            self.table.setItem(i, 0, QTableWidgetItem(str(p[0])))
            self.table.setItem(i, 1, QTableWidgetItem(p[1]))
            self.table.setItem(i, 2, QTableWidgetItem(str(p[3])))
            self.table.setItem(i, 3, QTableWidgetItem(str(p[2])))

    def agregar_producto(self):
        form = ProductForm(self)
        if form.exec_() == form.Accepted:
            # Aquí luego guardaremos en BD
            self.cargar_productos()
            # print("Producto agregado:",
            #       form.input_nombre.text(),
            #       form.input_precio.text(),
            #       form.input_cantidad.text(),
            #       form.input_codigo.text())

    def editar_producto(self):
        fila = self.table.currentRow()
        if fila >= 0:
            # Simulación: tomamos datos de la fila seleccionada
            producto = {
                "nombre": self.table.item(fila, 1).text() if self.table.item(fila, 1) else "",
                "precio": self.table.item(fila, 3).text() if self.table.item(fila, 3) else "",
                "cantidad": self.table.item(fila, 2).text() if self.table.item(fila, 2) else "",
                "codigo": "12345678"  # En el futuro vendrá de la BD
            }
            form = ProductForm(self, product=producto)
            if form.exec_() == form.Accepted:
                print("Producto editado:",
                      form.input_nombre.text(),
                      form.input_precio.text(),
                      form.input_cantidad.text(),
                      form.input_codigo.text())
    
    def ver_ingredientes(self):
        from ui.ingredientes_window_new import IngredientesWindow
        self.ingredientes_window_new = IngredientesWindow()
        self.ingredientes_window_new.show()

    def ver_postres(self):
        from ui.postres_window import PostresWindow
        self.postres_window = PostresWindow()
        self.postres_window.show()

    def eliminar_producto(self):
        fila = self.table.currentRow()
        if fila >= 0:
            self.table.removeRow(fila)

    def cerrar_app(self):
        reply = QMessageBox.question(
            self, 'Confirmar', '¿Seguro que quieres salir?',
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            self.close()
