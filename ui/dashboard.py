import os
from PyQt5.QtWidgets import(
    QWidget, 
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QMessageBox,
    QLabel,
    QFrame,
    QGridLayout,
    QProgressBar,
    QSizePolicy,
    QMenu
)
from PyQt5.QtCore import Qt, QSize, QPropertyAnimation, QEasingCurve, QParallelAnimationGroup
from PyQt5.QtGui import QIcon, QPixmap
from models.dashboard_model import get_summary_data

# Estilos inspirados en el archivo assets/index.html
DASHBOARD_STYLE = """
/* ---- Ventana Principal ---- */
#DashboardWindow {
    background-color: #f8f9fa; /* Color de fondo general */
    font-family: "Lato", sans-serif;
}

/* ---- Barra de Navegación Superior ---- */
#TopNavBar {
    background-color: #ffffff;
    border-bottom: 2px solid #e0e0e0; /* Simula el box-shadow */
    padding: 5px 20px;
}
#TopNavBar QLabel {
    color: #01041b;
    font-weight: bold;
}
#UserMenuButton {
    background-color: transparent;
    border: none;
    color: #01041b;
    font-weight: bold;
    padding: 5px;
    text-align: right;
}

/* ---- Barra Lateral (Sidebar) ---- */
#Sidebar {
    background-color: #f8f9fa;
    color: #676E8A;
    text-align: left;
    /* border-right: 1px solid #34495e; */
}

/* Botones de la barra lateral */
#Sidebar QPushButton {
    background-color: #f4f5fa;
    color: #01041b;
    border: none;
    padding: 10px 20px;
    text-align: left;
    font-size: 16px;
    font-weight: bold;
    line-height: 18px;
    text-transform: capitalize;
    margin-left: 1.5rem !important;
}
#Sidebar QPushButton:hover {
    background-color: #EDEDED; /* Azul un poco más claro */
    color: #FF7E41;
}
#Sidebar QPushButton:checked {
    background-color: #B8B4B4;
    color: #FF7E41;
}

/* Estilo para los sub-botones del inventario */
#SubMenuButton {
    padding-left: 40px; /* Indentación para que parezca un submenú */
    background-color: #f4f5fa;
    border: none;
    color: #676e8a;
    line-height: 18px;
    text-transform: capitalize;
}
#SubMenuButton:hover {
    background-color: #EDEDED;
    color: #FF7E41;
}

/* ---- Área de Contenido ---- */
#ContentArea {
    padding: 20px;
}

/* Título del Dashboard */
#TitleLabel {
    font-size: 28px;
    font-weight: bold;
    color: #676E8A;
    margin-bottom: 20px;
}

/* Tarjetas de Resumen */
.Card {
    background-color: #ffffff;
    border-radius: 8px;
    padding: 20px;
    /* Sombra sutil */
    border: 1px solid #e0e0e0;
}

.Card QLabel {
    background-color: transparent;
    border: none;
}

.Card #CardTitle {
    font-size: 14px;
    color: #888;
}

.Card #CardValue {
    font-size: 24px;
    font-weight: bold;
    color: #333;
}

/* Barras de Progreso */
QProgressBar {
    border: none;
    border-radius: 5px;
    background-color: #e0e0e0;
    height: 10px;
    text-align: center; /* Oculta el porcentaje */
}
QProgressBar::chunk {
    border-radius: 5px;
}
#InfoProgressBar::chunk { background-color: #3498db; }
#DangerProgressBar::chunk { background-color: #e74c3c; }
#SuccessProgressBar::chunk { background-color: #2ecc71; }

/* Contenedores de Gráficos/Tablas */
#ChartContainer {
    background-color: #ffffff;
    border-radius: 8px;
    border: 1px solid #e0e0e0;
    font-size: 18px;
    color: #bdc3c7;
    font-weight: bold;
}
"""

class DashboardWindow(QWidget):
    def __init__(self, open_ingredientes, open_postres, open_ventas, open_reportes):
        super().__init__()
        self.setWindowTitle("Menú Principal - Dulce Magia")
        self.setObjectName("DashboardWindow")
        self.setStyleSheet(DASHBOARD_STYLE)
        self.showMaximized() # Iniciar maximizado

        # --- Callbacks para abrir otras ventanas ---
        self.open_ingredientes = open_ingredientes
        self.open_postres = open_postres
        self.open_ventas = open_ventas
        self.open_reportes = open_reportes

        # --- Layout Raíz (Vertical) ---
        root_layout = QVBoxLayout(self)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)

        # --- 1. Barra de Navegación Superior ---
        top_nav_bar = self.create_top_nav_bar()
        root_layout.addWidget(top_nav_bar)

        # --- Contenedor para Sidebar y Contenido ---
        main_content_widget = QWidget()
        main_layout = QHBoxLayout(main_content_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # --- 1. Barra Lateral (Sidebar) ---
        self.sidebar = QWidget()
        self.sidebar.setObjectName("Sidebar")
        self.sidebar.setFixedWidth(220) # Ancho inicial
        sidebar_layout = QVBoxLayout(self.sidebar)
        sidebar_layout.setContentsMargins(0, 0, 0, 0)
        sidebar_layout.setSpacing(5)

        # Botón de Hamburguesa para colapsar toda la barra
        self.btn_toggle = QPushButton("")
        self.btn_toggle.setIcon(QIcon(os.path.join("assets", "icons", "menu.svg")))
        self.btn_toggle.setIconSize(QSize(24, 24))
        self.btn_toggle.clicked.connect(self.toggle_sidebar)
        sidebar_layout.addWidget(self.btn_toggle)

        # --- Menu - Panel principal ---
        self.btn_panel_principal = self.create_sidebar_button("Panel Principal", "dashboard.svg", self.open_postres)
        sidebar_layout.addWidget(self.btn_panel_principal)

        # --- Menú Inventario (Desplegable) ---
        self.inventario_container = QWidget()
        inventario_layout = QVBoxLayout(self.inventario_container)
        inventario_layout.setContentsMargins(0,0,0,0)
        inventario_layout.setSpacing(0)

        self.btn_inventario_toggle = self.create_sidebar_button("Inventario", "inventario.png", self.toggle_inventario_submenu)
        self.inventario_arrow = QLabel("▶") # Icono de toggle
        self.inventario_arrow.setStyleSheet("color: #01041b; padding-right: 15px;")
        self.btn_inventario_toggle.setLayout(QHBoxLayout())
        self.btn_inventario_toggle.layout().addWidget(QLabel("  Inventario"), 1) # El texto se estira
        self.btn_inventario_toggle.layout().addWidget(self.inventario_arrow)

        self.submenu_container = QWidget()
        self.submenu_container.hide() # Oculto por defecto
        submenu_layout = QVBoxLayout(self.submenu_container)
        submenu_layout.setContentsMargins(0,0,0,0)
        submenu_layout.setSpacing(0)
        self.btn_ingredientes = self.create_sidebar_button("Ingredientes", "ingredient.png", self.open_ingredientes, is_submenu=True)
        self.btn_postres = self.create_sidebar_button("Postres", "dessert.png", self.open_postres, is_submenu=True)
        submenu_layout.addWidget(self.btn_ingredientes)
        submenu_layout.addWidget(self.btn_postres)

        inventario_layout.addWidget(self.btn_inventario_toggle)
        inventario_layout.addWidget(self.submenu_container)
        sidebar_layout.addWidget(self.inventario_container)

        # --- Otros Botones de Navegación ---
        self.btn_ventas = self.create_sidebar_button("Ventas", "sales.png", self.open_ventas)
        self.btn_reportes = self.create_sidebar_button("Reportes", "report.png", self.open_reportes)
        sidebar_layout.addWidget(self.btn_ventas)
        sidebar_layout.addWidget(self.btn_reportes)
        sidebar_layout.addStretch() # Empuja el botón de cerrar hacia abajo

        self.btn_close = self.create_sidebar_button("Cerrar", "close.png", self.cerrar_app)
        sidebar_layout.addWidget(self.btn_close)

        # --- 2. Área de Contenido ---
        content_area = QWidget()
        content_area.setObjectName("ContentArea")
        content_layout = QVBoxLayout(content_area)

        # Título
        title_label = QLabel("Panel Principal")
        title_label.setObjectName("TitleLabel")
        content_layout.addWidget(title_label)

        # Cargar datos y crear tarjetas de resumen
        self.load_dashboard_data(content_layout)

        # Contenedores de Gráficos/Tablas
        charts_layout = QGridLayout()
        charts_layout.addWidget(self.create_placeholder_card("Resumen de Ingresos"), 0, 0, 1, 2) # Fila 0, Col 0, Ocupa 1 fila, 2 columnas
        charts_layout.addWidget(self.create_placeholder_card("Productos Top"), 1, 0)
        charts_layout.addWidget(self.create_placeholder_card("Resumen de Órdenes"), 1, 1)
        content_layout.addLayout(charts_layout)

        # --- Ensamblar Layout Principal ---
        main_layout.addWidget(self.sidebar)
        main_layout.addWidget(content_area, 1) # El contenido se estira
        
        root_layout.addWidget(main_content_widget)

    def create_top_nav_bar(self):
        top_nav_bar = QWidget()
        top_nav_bar.setObjectName("TopNavBar")
        top_nav_bar.setFixedHeight(60)
        layout = QHBoxLayout(top_nav_bar)

        # Logo y Nombre de la empresa
        logo = QLabel()
        logo.setPixmap(QPixmap(os.path.join("assets", "images", "logo.png")).scaled(40, 40, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        company_name = QLabel("Dulce Magia")
        company_name.setFont(self.font()) # Asegura que use la fuente correcta

        layout.addWidget(logo)
        layout.addWidget(company_name)
        layout.addStretch()

        # Menú de usuario
        user_greeting = QLabel("Hola, Admin")
        self.user_menu_button = QPushButton("Admin")
        self.user_menu_button.setObjectName("UserMenuButton")
        
        # Crear menú desplegable
        menu = QMenu(self)
        menu.addAction("Perfil", lambda: print("Abrir perfil..."))
        menu.addAction("Cerrar Sesión", self.cerrar_app)
        self.user_menu_button.setMenu(menu)

        layout.addWidget(user_greeting)
        layout.addWidget(self.user_menu_button)

        return top_nav_bar

    def load_dashboard_data(self, layout):
        """
        Carga los datos del modelo y crea/actualiza las tarjetas de resumen.
        """
        data = get_summary_data()

        cards_layout = QHBoxLayout()
        # Formateamos los valores para mostrarlos en las tarjetas
        cards_layout.addWidget(self.create_summary_card("Ventas Totales", f"${data['total_sales']:,.2f}", 85, "InfoProgressBar"))
        cards_layout.addWidget(self.create_summary_card("Costo Total Inventario", f"${data['total_cost']:,.2f}", 60, "DangerProgressBar"))
        cards_layout.addWidget(self.create_summary_card("Postres en Stock", f"{data['total_products']}", 75, "SuccessProgressBar"))
        
        layout.addLayout(cards_layout)

    def create_sidebar_button(self, text, icon_name, on_click, is_submenu=False):
        button = QPushButton(f"  {text}")
        button.setIcon(QIcon(os.path.join("assets", "icons", icon_name)))
        button.setIconSize(QSize(20, 20))
        button.clicked.connect(on_click)
        if is_submenu:
            button.setObjectName("SubMenuButton")
            button.setIconSize(QSize(16, 16)) # Iconos más pequeños para submenús
        return button

    def create_summary_card(self, title, value, progress, progress_id):
        card = QFrame()
        card.setObjectName("Card")
        card.setProperty("class", "Card") # Para aplicar estilo
        layout = QVBoxLayout(card)

        title_label = QLabel(title)
        title_label.setObjectName("CardTitle")
        value_label = QLabel(value)
        value_label.setObjectName("CardValue")
        
        progress_bar = QProgressBar()
        progress_bar.setObjectName(progress_id)
        progress_bar.setValue(progress)
        progress_bar.setTextVisible(False)

        layout.addWidget(title_label)
        layout.addWidget(value_label)
        layout.addSpacing(10)
        layout.addWidget(progress_bar)
        return card

    def create_placeholder_card(self, text):
        card = QLabel(text)
        card.setObjectName("ChartContainer")
        card.setAlignment(Qt.AlignCenter)
        card.setMinimumHeight(200)
        card.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        return card

    def toggle_inventario_submenu(self):
        is_hidden = self.submenu_container.isHidden()

        if is_hidden:
            self.inventario_arrow.setText("▼")
            self.submenu_container.show()
        else:
            self.inventario_arrow.setText("▶")
            self.submenu_container.hide()

        # Animación (opcional, pero le da un buen toque)
        self.animation = QPropertyAnimation(self.submenu_container, b"maximumHeight")
        self.animation.setDuration(300)
        if is_hidden:
            self.animation.setStartValue(0)
            self.animation.setEndValue(self.submenu_container.sizeHint().height())
        else:
            self.animation.setStartValue(self.submenu_container.height())
            self.animation.setEndValue(0)
        self.animation.setEasingCurve(QEasingCurve.InOutCubic)
        self.animation.start()

    def toggle_sidebar(self):
        current_width = self.sidebar.width()
        target_width = 60 if current_width > 100 else 220

        self.animation = QPropertyAnimation(self.sidebar, b"minimumWidth")
        self.animation.setDuration(300)
        self.animation.setStartValue(current_width)
        self.animation.setEndValue(target_width)
        self.animation.setEasingCurve(QEasingCurve.InOutCubic)
        self.animation.start()

        # Ocultar/Mostrar texto de los botones
        is_collapsed = target_width == 60
        for button in self.sidebar.findChildren(QPushButton):
            if button != self.btn_toggle:
                if is_collapsed:
                    button.setText("")
                else:
                    # Re-establecer el texto original (asumiendo un formato)
                    if button == self.btn_inventario_toggle:
                        # El texto está en un QLabel hijo, no lo tocamos
                        pass
                    elif button == self.btn_ingredientes: button.setText("  Ingredientes")
                    elif button == self.btn_postres: button.setText("  Postres")
                    elif button == self.btn_ventas: button.setText("  Ventas")
                    elif button == self.btn_reportes: button.setText("  Reportes")
                    elif button == self.btn_close: button.setText("  Cerrar")

    def cerrar_app(self):
        reply = QMessageBox.question(
            self, 'Confirmar', '¿Seguro que quieres salir?',
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            self.close()
