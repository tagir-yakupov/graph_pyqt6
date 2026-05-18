import sys
import numpy as np
from PyQt6 import uic
from PyQt6.QtWidgets import QApplication, QMainWindow, QMessageBox


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("interface.ui", self)

        self.setWindowTitle("График функции")
        self.pushButton_plot.clicked.connect(self.plot_function)

        self.widget_graph.showGrid(x=True, y=True)
        self.widget_graph.setLabel("bottom", "x")
        self.widget_graph.setLabel("left", "f(x)")

    def plot_function(self):
        try:
            formula = self.lineEdit_formula.text()
            x_start = float(self.lineEdit_start.text())
            x_end = float(self.lineEdit_end.text())

            if x_start >= x_end:
                raise ValueError("Начало диапазона должно быть меньше конца")

            x = np.linspace(x_start, x_end, 1000)
            
            safe_dict = {
                "x": x,
                "sin": np.sin,
                "cos": np.cos,
                "tan": np.tan,
                "exp": np.exp,
                "log": np.log,
                "sqrt": np.sqrt,
                "abs": np.abs,
                "pi": np.pi,
                "e": np.e
            }
            
            y = eval(formula, {"__builtins__": None}, safe_dict)

            self.widget_graph.clear()
            self.widget_graph.plot(x, y, pen="b", width=2)

        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Ошибка ввода или вычисления:\n{str(e)}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
