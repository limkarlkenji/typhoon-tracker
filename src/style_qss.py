from theme import COLORS

C = COLORS

STYLE = """
/* GLOBAL */
QMainWindow, QDialog, QWidget#centralwidget {
    background-color: %(background)s;
}

QWidget {
    color: %(text)s;
    font-family: "Segoe UI";
    font-size: 12px;
}

/* CONTAINERS */
QWidget[container="true"],
QFrame {
    background-color: transparent;
    border: none;
}

/* CARDS */
QFrame[card="true"],
QWidget[card="true"],
QWidget[panel="true"] {
    background-color: %(surface)s;
    border: 1px solid %(border)s;
    border-radius: 10px;
}

/* LABELS */
QLabel {
    background-color: transparent;
    color: %(text)s;
}

QLabel[heading="true"] {
    color: %(heading)s;
    font-size: 23px;
    font-weight: bold;
}

QLabel[muted="true"] {
    color: %(muted)s;
}

/* BUTTONS */
QPushButton {
    background-color: %(primary)s;
    color: %(white)s;
    border: 1px solid %(primary)s;
    border-radius: 6px;
    padding: 7px 14px;
    font-weight: 600;
}

QPushButton:hover {
    background-color: %(primary_hover)s;
    border-color: %(primary_hover)s;
}

QPushButton:pressed {
    background-color: %(primary_pressed)s;
}

/* SECONDARY BUTTON */
QPushButton[secondary="true"] {
    background-color: %(surface)s;
    color: %(primary)s;
    border: 1px solid %(border)s;
}

/* GROUP BOX */
QGroupBox {
    background-color: transparent;
    border: 1px solid %(border)s;
    border-radius: 10px;
    margin-top: 18px;
    padding: 12px;
}

QGroupBox::title {
    subcontrol-origin: margin;
    left: 12px;
    padding: 0 6px;
    background-color: %(background)s;
    color: %(heading)s;
    font-weight: bold;
}


/* LINE EDIT */
QLineEdit {
    background-color: %(surface)s;
    color: %(text)s;

    border: 1px solid %(border)s;
    border-radius: 6px;

    padding: 7px 10px;
    min-height: 18px;

    selection-background-color: %(selection)s;
    selection-color: %(primary)s;
}

QLineEdit:hover {
    border: 1px solid #B8C8E0;
}

QLineEdit:focus {
    border: 1px solid %(primary)s;
    background-color: %(surface)s;
}

QLineEdit:disabled {
    background-color: %(surface_alt)s;
    color: %(muted)s;
    border-color: %(border)s;
}

QLineEdit[error="true"] {
    border: 1px solid %(danger)s;
}


/* TABLES */
QTableWidget, QTableView {
    background-color: %(surface)s;
    alternate-background-color: %(surface_alt)s;
    color: %(text)s;

    border: 1px solid %(border)s;
    border-radius: 8px;

    gridline-color: %(border_light)s;

    selection-background-color: %(selection)s;
    selection-color: %(primary)s;

    outline: none;
}

QTableWidget::viewport,
QTableView::viewport {
    background-color: %(surface)s;
}

QTableWidget::item,
QTableView::item {
    background-color: %(surface)s;
    color: %(text)s;
    padding: 3px 6px;
    border: none;
}

QTableWidget::item:alternate,
QTableView::item:alternate {
    background-color: %(surface_alt)s;
}

QTableWidget::item:selected,
QTableView::item:selected {
    background-color: %(selection)s;
    color: %(primary)s;
}

QHeaderView::section {
    background-color: %(background)s;
    color: %(text)s;
    border: none;
    border-bottom: 1px solid %(border)s;
    padding: 6px 7px;
    font-size: 11px;
    font-weight: 600;
}

QTableWidget::item, QTableView::item {
    padding: 3px 6px;
    border: none;
}

QHeaderView::section {
    background-color: %(background)s;
    color: %(text)s;
    border: none;
    border-bottom: 1px solid %(border)s;
    padding: 6px 7px;
    font-size: 11px;
    font-weight: 600;
}

/* TOP-LEFT TABLE CORNER */
QTableCornerButton::section {
    background-color: %(background)s;
    border: none;
    border-right: 1px solid %(border)s;
    border-bottom: 1px solid %(border)s;
}

/* SCROLL AREAS */
QScrollArea {
    background-color: transparent;
    border: none;
}

/* SCROLLBARS */
QScrollBar:vertical {
    background-color: %(background)s;
    width: 8px;
    border-radius: 4px;
}

QScrollBar::handle:vertical {
    background-color: %(border)s;
    border-radius: 4px;
    min-height: 25px;
}

QScrollBar::handle:vertical:hover {
    background-color: %(primary)s;
}

QScrollBar::add-line:vertical,
QScrollBar::sub-line:vertical {
    height: 0;
}

/* SPLITTER */
QSplitter::handle {
    background-color: %(border)s;
}

QSplitter::handle:hover {
    background-color: %(primary)s;
}
""" % C


def get_stylesheet():
    return STYLE
