import os
from PyQt5.QtCore import Qt, QPoint
from PyQt5.QtGui import QPixmap, QPainter
from PyQt5.QtWidgets import (
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout
)

# Estilos inspirados en el archivo auth-sign-in.html
LOGIN_STYLE = """
/* Contenedor principal tipo "tarjeta" */
#LoginWindow {
    background-color: #ffffff;
    border-radius: 8px;
}

/* Panel izquierdo del formulario */
#LeftPanel {
    /* Fondo blanco semi-transparente para ver la imagen de atrás */
    background-color: rgba(255, 255, 255, 0.9);
    border-radius: 8px;
}

/* Título "Iniciar Sesión" */
#TitleLabel {
    font-size: 24px;
    font-weight: bold;
    color: #333;
}

/* Subtítulo "Dulce Magia" */
#SubtitleLabel {
    font-size: 14px;
    color: #888;
    margin-bottom: 20px;
}

/* Campos de texto */
QLineEdit {
    border: 1px solid #e0e0e0;
    border-radius: 4px;
    padding: 12px 10px;
    font-size: 14px;
    background-color: #f5f5f5;
}
QLineEdit:focus {
    border: 1px solid #1976D2; /* Azul primario */
    background-color: #ffffff;
}

/* Botón de Login */
QPushButton {
    background-color: #1976D2; /* Azul primario */
    color: white;
    border-radius: 4px;
    padding: 12px;
    font-size: 14px;
    font-weight: bold;
    border: none;
}
QPushButton:hover {
    background-color: #1565C0; /* Un azul más oscuro */
}

/* Botón para cerrar */
#CloseButton {
    /* background-color: transparent;
    border: none;
    font-size: 20px;
    font-weight: bold;
    color: #999; */
    background-color: #F54927; /* Rojo primario */
    color: white;
    border-radius: 4px;
    padding: 12px;
    font-size: 14px;
    font-weight: bold;
    border: none;
}
#CloseButton:hover {
    /* color: #333; */
    background-color: #C82909; /* Un rojo más oscuro */
}
"""

class LoginWindow(QWidget):
    def __init__(self, on_login_success):
        super().__init__()
        self.on_login_success = on_login_success
        self.setWindowTitle("Login - Dulce Magia")
        self.setFixedSize(750, 500)
        self.setObjectName("LoginWindow")
        self.setStyleSheet(LOGIN_STYLE)

        # Cargar la imagen de fondo
        self.background_pixmap = QPixmap(os.path.join("assets", "images", "sign-bg.png"))

        # Hacer la ventana sin bordes y permitir moverla
        self.setWindowFlags(Qt.FramelessWindowHint)
        self.old_pos = self.pos()

        # --- Layout Principal (centra el panel del formulario) ---
        main_layout = QHBoxLayout(self)
        main_layout.setAlignment(Qt.AlignCenter)

        # --- Panel Izquierdo (Formulario) ---
        left_panel = QWidget()
        left_panel.setObjectName("LeftPanel")
        left_layout = QVBoxLayout(left_panel)
        left_layout.setContentsMargins(40, 20, 40, 40)
        left_layout.setAlignment(Qt.AlignCenter)
        left_panel.setFixedSize(350, 420)
        
        # Títulos
        title = QLabel("Iniciar Sesión")
        title.setObjectName("TitleLabel")
        title.setAlignment(Qt.AlignCenter)
        subtitle = QLabel("💖 Dulce Magia 💖")
        subtitle.setObjectName("SubtitleLabel")
        subtitle.setAlignment(Qt.AlignCenter)

        # Campos de texto
        self.user_input = QLineEdit()
        self.user_input.setPlaceholderText("Usuario")
        self.pass_input = QLineEdit()
        self.pass_input.setPlaceholderText("Contraseña")
        self.pass_input.setEchoMode(QLineEdit.Password)

        # Botón de login
        self.login_button = QPushButton("Iniciar Sesión")
        self.login_button.clicked.connect(self.login)

        # Botón de cerrar
        self.close_btn = QPushButton("Cerrar")
        self.close_btn.setObjectName("CloseButton")
        self.close_btn.clicked.connect(self.close)

        # Añadir widgets al layout izquierdo
        left_layout.addWidget(title)
        left_layout.addWidget(subtitle)
        left_layout.addSpacing(20)
        left_layout.addWidget(self.user_input)
        left_layout.addSpacing(15)
        left_layout.addWidget(self.pass_input)
        left_layout.addSpacing(30)
        left_layout.addWidget(self.login_button)
        left_layout.addSpacing(10)
        left_layout.addWidget(self.close_btn)
        left_layout.addStretch() # Empuja todo hacia arriba

        main_layout.addWidget(left_panel)

    def login(self):
        # Por ahora sin validación
        self.on_login_success()
        self.close()

    # --- Métodos para mover la ventana sin bordes ---
    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.old_pos = event.globalPos()

    def mouseMoveEvent(self, event):
        if event.buttons() == Qt.LeftButton:
            delta = QPoint(event.globalPos() - self.old_pos)
            self.move(self.x() + delta.x(), self.y() + delta.y())
            self.old_pos = event.globalPos()

    # --- Método para dibujar el fondo ---
    def paintEvent(self, event):
        painter = QPainter(self)
        # Dibuja la imagen de fondo, escalada para llenar toda la ventana
        painter.drawPixmap(self.rect(), self.background_pixmap)
        super().paintEvent(event) # Llama al evento original para dibujar los hijos
