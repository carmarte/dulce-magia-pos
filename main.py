import sys
from PyQt5.QtWidgets import QApplication, QMessageBox
from utils.ui_styles import STYLE
from ui.login import LoginWindow
from ui.dashboard import DashboardWindow
from ui.ingredientes_window_new import IngredientesWindow
from ui.postres_window_new import PostresWindow
from ui.ventas import VentasWindow
from ui.reportes import ReportesWindow
from database.db import init_db

class App:
    def __init__(self):
        self.app = QApplication(sys.argv)
        self.app.setStyleSheet(STYLE)
        init_db()

        self.login_window = LoginWindow(self.show_menu)
        self.dashboard_window = None
        self.ingredientes_window = None
        self.postres_window = None
        self.ventas_window = None
        self.reportes_window = None

    def show_login(self):
        self.login_window.show()
        sys.exit(self.app.exec_())

    def show_menu(self):
        self.dashboard_window = DashboardWindow(self.show_ingredientes, self.show_postres, self.show_ventas, self.show_reportes)
        self.dashboard_window.show()

    def show_ingredientes(self):
        self.ingredientes_window = IngredientesWindow()
        self.ingredientes_window.show()

    def show_postres(self):
        self.postres_window = PostresWindow()
        self.postres_window.show()

    def show_ventas(self):
        self.ventas_window = VentasWindow()
        self.ventas_window.show()

    def show_reportes(self):
        self.reportes_window = ReportesWindow()
        self.reportes_window.show()
    
    def cerrar_app(self):
        reply = QMessageBox.question(
            self, 'Confirmar', '¿Seguro que quieres salir?',
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            self.close()

if __name__ == "__main__":
    application = App()
    application.show_login()
