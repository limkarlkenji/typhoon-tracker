from PyQt6.QtCore import Qt, QAbstractTableModel
from PyQt6.QtWidgets import QWidget, QHBoxLayout, QTableView
import views.view_utils as view_utils
import pandas as pd

class ViewTyphoonTrack(QWidget):
    def __init__(self):
        super().__init__()
        self.table : QTableView | None = QTableView()
        self.model : TyphoonTrackModel | None = TyphoonTrackModel(None)
        self.layout : QHBoxLayout | None = QHBoxLayout()

    def create_tracks(self):
        typhoon_tracks, typhoon_tracks_layout = view_utils._create_container("Tracks")
        self.table.setModel(self.model)
        self.table.setAlternatingRowColors(True)
        self.table.setStyleSheet("")

        typhoon_tracks_layout.addWidget(self.table)
        self.layout.addWidget(typhoon_tracks)
        return self

    def update_tracks(self, tracks):
        self.model.set_dataframe(tracks)
        self.table.resizeColumnsToContents()
        self.table.resizeRowsToContents()

class TyphoonTrackModel(QAbstractTableModel):
    def __init__(self, dataframe=None):
        super().__init__()
        self._dataframe = (
            dataframe if dataframe is not None
            else pd.DataFrame()
        )

    def rowCount(self, parent=None):
        return len(self._dataframe.index)

    def columnCount(self, parent=None):
        return len(self._dataframe.columns)

    def data(self, index, role=Qt.ItemDataRole.DisplayRole):
        if not index.isValid():
            return None

        if role == Qt.ItemDataRole.DisplayRole:
            value = self._dataframe.iloc[
                index.row(), index.column()
            ]

            return "" if pd.isna(value) else str(value)

        return None

    def headerData(self, section, orientation, role=Qt.ItemDataRole.DisplayRole):
        if role == Qt.ItemDataRole.DisplayRole:
            if orientation == Qt.Orientation.Horizontal:
                return str(self._dataframe.columns[section])

            if orientation == Qt.Orientation.Vertical:
                return str(self._dataframe.index[section])

        return None

    def set_dataframe(self, dataframe):
        self.beginResetModel()

        self._dataframe = (
            dataframe if dataframe is not None
            else pd.DataFrame()
        )

        self.endResetModel()