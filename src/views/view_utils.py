from PyQt6.QtWidgets import QVBoxLayout, QGroupBox   

def _create_container(title):
    groupbox = QGroupBox()
    groupbox.setStyleSheet("""
        QGroupBox {
            border: 2px solid gray;
            border-radius: 8px;
            margin-top: 10px;
            padding: 10px;
        }

        QGroupBox::title {
            subcontrol-origin: margin;
            left: 10px;
            padding: 0 5px;
        }

        QLabel {
            border: none;
            padding: 5px;
        }
    """)
    groupbox.setTitle(title)
    layout = QVBoxLayout(groupbox)

    return groupbox, layout