from PyQt5 import uic
from PyQt5.QtWidgets import QMainWindow
from psp.ejercicio2 import PSP2

class VentanaPSP2(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/ventana.ui.ui", self)  # tu archivo de Qt Designer

        # Conectar el botón con el nombre correcto
        self.boton_calcular.clicked.connect(self.calcular)

    def calcular(self):
        # Datos de ejemplo para PSP2
        x = [130, 650, 99, 150, 128, 302, 95, 945, 368, 961]
        y = [186, 699, 132, 272, 291, 331, 199, 1890, 788, 1601]

        modelo = PSP2(x, y)

        b1 = modelo.calcular_b1()
        b0 = modelo.calcular_b0()
        r2 = modelo.calcular_r2()

        try:
            xk = float(self.edit_xk.text())
        except:
            xk = 386  # valor por defecto

        yk = modelo.predecir(xk)

        # Mostrar resultados en los labels
        self.label_b1.setText(f"B1: {b1:.4f}")
        self.label_b0.setText(f"B0: {b0:.4f}")
        self.label_r2.setText(f"r2: {r2:.4f}")
        self.label_yk.setText(f"yk: {yk:.4f}")
