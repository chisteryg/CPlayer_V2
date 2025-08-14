import sys

from PySide6.QtCore import Signal, QObject
from PySide6.QtGui import Qt
from PySide6.QtWidgets import QWidget, QApplication

from ui.tools.sub_ui_v2.playlist_item import Ui_playlist_item


class PlaylistItem(QWidget, Ui_playlist_item):

    def __init__(self, parent: QObject = None):
        super().__init__()
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground)
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)

        # self.setAttribute(Qt.WidgetAttribute.WA_NoSystemBackground, False)
        # self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint)  # 保留无边框设置，置顶

        # self.setWindowFlags(Qt.WindowType.FramelessWindowHint)  # 无边框设置
        # self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)  # 取消注释，启用透明背景
        self.setupUi(self)
        self.setParent(parent)

        # self.show()

    def set_playlist_name(self, music_name: str):
        # 设置歌单名称
        self.playlist_name_lab.setText(music_name)
        return

    def set_img(self, img_path: str):
        # 设置图片
        self.img_btn.setStyleSheet(f'''border-image: url({img_path});''')
        return

    def set_playlist_id(self, playlist_id: str):
        # 设置歌单id
        playlist_id = str(playlist_id)
        self.playlist_name_lab.setProperty('playlist_id', playlist_id)
        self.img_btn.setProperty('playlist_id', playlist_id)
        return

    def connect_signal(self, func):
        # 连接信号
        self.playlist_name_lab.leftclick.connect(lambda info: func(info['playlist_id']))
        self.img_btn.leftclick.connect(lambda info: func(info['playlist_id']))
        return


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = PlaylistItem(None)

    window.show()
    sys.exit(app.exec())