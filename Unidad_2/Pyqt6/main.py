import sys
from pathlib import Path
from PyQt6.QtWidgets import QApplication, QMainWindow, QMessageBox, QTableWidgetItem
from PyQt6.uic import loadUi

CARPETA = Path(__file__).parent


class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        loadUi(str(CARPETA / "registro_personas.ui"), self)

        self.pushButton.clicked.connect(self.guardarDatos)
        self.pushButton_2.clicked.connect(self.limpiarCampos)

    def guardarDatos(self):
        nombre = self.lineEdit.text().strip()
        apellido = self.lineEdit_2.text().strip()
        cedula = self.lineEdit_3.text().strip()
        celular = self.lineEdit_4.text().strip()
        direccion = self.plainTextEdit.toPlainText().strip()

        if self.radioButton_2.isChecked():
            genero = self.radioButton_2.text()
        elif self.radioButton.isChecked():
            genero = self.radioButton.text()
        else:
            genero = "No especificado"

        estado_civil = self.comboBox.currentText()
        acepta_terminos = "Sí" if self.checkBox.isChecked() else "No"

        print(f"Nombre:       {nombre}")
        print(f"Apellido:     {apellido}")
        print(f"Cédula:       {cedula}")
        print(f"Celular:      {celular}")
        print(f"Dirección:    {direccion}")
        print(f"Género:       {genero}")
        print(f"Estado Civil: {estado_civil}")
        print(f"Términos:     {acepta_terminos}")

        fila = self.tableWidget.rowCount()
        self.tableWidget.insertRow(fila)

        valores = [nombre,apellido,cedula,celular,direccion,estado_civil,genero]
        for col, valor in enumerate(valores):
            self.tableWidget.setItem(fila, col, QTableWidgetItem(valor))

    def limpiarCampos(self):
        self.lineEdit.clear()
        self.lineEdit_2.clear()
        self.lineEdit_3.clear()
        self.lineEdit_4.clear()
        self.plainTextEdit.clear()

        self.radioButton_2.setAutoExclusive(False)
        self.radioButton.setAutoExclusive(False)
        self.radioButton_2.setChecked(False)
        self.radioButton.setChecked(False)
        self.radioButton_2.setAutoExclusive(True)
        self.radioButton.setAutoExclusive(True)

        self.comboBox.setCurrentIndex(0)
        self.checkBox.setChecked(False)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana_principal = VentanaPrincipal()
    ventana_principal.show()
    sys.exit(app.exec())