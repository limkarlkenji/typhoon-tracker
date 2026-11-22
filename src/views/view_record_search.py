from PyQt6.QtWidgets import QWidget, QHBoxLayout
from PyQt6.QtWidgets import QHBoxLayout, QLineEdit, QPushButton   


class ViewRecordSearch(QWidget):
    def __init__(self):
        super().__init__()
        self.layout : QHBoxLayout | None = QHBoxLayout()

    def create(self):
        self.__input_field__ = QLineEdit()
        self.__input_field__.setPlaceholderText("Type something here...")
        self.__submit_btn__ = QPushButton("Submit")

        self.layout.addWidget(self.__input_field__)
        self.layout.addWidget(self.__submit_btn__)

        return self

    def _set_search_button_clicked(self, method):
        self.__submit_btn__.clicked.connect(lambda:method(self.__input_field__.text()))