import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QLabel,
                            QLineEdit, QTextEdit, QComboBox, QCheckBox,
                            QRadioButton, QPushButton, QTableWidget,
                            QTableWidgetItem, QMessageBox,
                            QVBoxLayout, QHBoxLayout, QFormLayout)

app = QApplication(sys.argv)
ventana = QMainWindow()
ventana.setWindowTitle("Registro de Socios")
ventana.resize(700, 700)
contenedor = QWidget()
columna = QVBoxLayout()

txt_cedula = QLineEdit()
txt_cedula.setPlaceholderText("Ingrese la cedula")

txt_nombre = QLineEdit()
txt_nombre.setPlaceholderText("Ingrese el nombre")

txt_telefono = QLineEdit()
txt_telefono.setPlaceholderText("Ingrese el telefono")

txt_direccion = QTextEdit()
txt_direccion.setPlaceholderText("Ingrese la direccion")
txt_direccion.setMaximumHeight(60)

cbx_tipo_cuenta = QComboBox()
cbx_tipo_cuenta.addItems(["Seleccione", "Ahorros", "Corriente"])

rb_masculino = QRadioButton("Masculino")
rb_femenino = QRadioButton("Femenino")
l_genero = QHBoxLayout()
l_genero.addWidget(rb_masculino)
l_genero.addWidget(rb_femenino)

chk_terminos = QCheckBox("Acepto los terminos y condiciones")

btn_guardar = QPushButton("Guardar socio")
btn_limpiar = QPushButton("Limpiar formulario")

tabla = QTableWidget(0, 6)
tabla.setHorizontalHeaderLabels(["Cedula", "Nombre", "Tipo de cuenta", "Genero", "Direccion", "Telefono"])

def limpiar_formulario():
    txt_cedula.clear()
    txt_nombre.clear()
    txt_direccion.clear()
    cbx_tipo_cuenta.setCurrentIndex(0)
    rb_masculino.setChecked(False)
    rb_femenino.setChecked(False)
    chk_terminos.setChecked(False)
    txt_telefono.clear()

def guardar_socio():
    cedula = txt_cedula.text()
    nombre = txt_nombre.text()
    direccion = txt_direccion.toPlainText()
    tipo_cuenta = cbx_tipo_cuenta.currentText()
    telefono = txt_telefono.text()

    genero = ""
    if rb_masculino.isChecked():
        genero = "Masculino"
    elif rb_femenino.isChecked():
        genero = "Femenino"
    if cedula == "" or nombre == "" or telefono == "" or direccion == "" or genero == "" or not chk_terminos.isChecked():
        QMessageBox.warning(ventana, "Error", "Complete todos los campos")
        return

    fila = tabla.rowCount()
    tabla.insertRow(fila)
    tabla.setItem(fila, 0, QTableWidgetItem(cedula))
    tabla.setItem(fila, 1, QTableWidgetItem(nombre))
    tabla.setItem(fila, 2, QTableWidgetItem(tipo_cuenta))
    tabla.setItem(fila, 3, QTableWidgetItem(genero))
    tabla.setItem(fila, 4, QTableWidgetItem(direccion))
    tabla.setItem(fila, 5, QTableWidgetItem(telefono))

    QMessageBox.information(ventana, "Informacion", "Socio guardado")
    limpiar_formulario()

btn_guardar.clicked.connect(guardar_socio)
btn_limpiar.clicked.connect(limpiar_formulario)

formulario = QFormLayout()
formulario.addRow("Cedula:", txt_cedula)
formulario.addRow("Nombre:", txt_nombre)
formulario.addRow("Direccion:", txt_direccion)
formulario.addRow("Tipo de cuenta:", cbx_tipo_cuenta)
formulario.addRow("Genero:", l_genero)
formulario.addRow("Terminos: ", chk_terminos)
formulario.addRow("Telefono:", txt_telefono)

l_botones = QHBoxLayout()
l_botones.addWidget(btn_guardar)
l_botones.addWidget(btn_limpiar)

columna.addLayout(formulario)
columna.addLayout(l_botones)
columna.addWidget(tabla)

contenedor.setLayout(columna)
ventana.setCentralWidget(contenedor)
ventana.show()
sys.exit(app.exec())