import sys
from PyQt6.QtWidgets import QApplication, QMainWindow

app = QApplication(sys.argv)  
ventana = QMainWindow()      
ventana.setWindowTitle("Jose")
ventana.resize(500, 500)
ventana.show()
sys.exit(app.exec())       