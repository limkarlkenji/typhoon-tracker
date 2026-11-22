import sys
from PyQt6.QtWidgets import QApplication, QMainWindow
from PyQt6.QtCore import Qt, pyqtSignal
import views
from style_qss import get_stylesheet

class MainWindow(QMainWindow):
    on_ready = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.setWindowTitle("disaster_track")

        self.central = views.view_main.ViewMain(self)
        self.setCentralWidget(self.central.main)
        self.centralWidget().setObjectName("centralwidget")
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.on_ready.emit()


def main():
    app = QApplication(sys.argv)
    app.setStyleSheet(get_stylesheet())
    window = MainWindow()
    window.show()


    sys.exit(app.exec())

if __name__ == "__main__":
    main()