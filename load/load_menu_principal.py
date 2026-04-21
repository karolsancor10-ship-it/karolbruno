from PyQt5 import QtWidgets, uic
from load.load_menu_principal import VentanaSimpson

class MenuPrincipal(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/menu_principal.ui", self)

        self.boton_caso2.clicked.connect(self.abrir_simpson)

    def abrir_simpson(self):
        self.ventana = VentanaSimpson()
        self.ventana.show()