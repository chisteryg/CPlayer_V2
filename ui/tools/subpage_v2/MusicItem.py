import sys
from pprint import pprint

from PySide6.QtCore import Qt, QObject, Signal
from PySide6.QtWidgets import QWidget,  QApplication

from ui.tools.sub_ui_v2.music_item import Ui_music_item


class MusicItem(QWidget, Ui_music_item):
    def __init__(self, parent: QObject = None):
        super().__init__()
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground)
        # self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground)
        # self.setWindowFlags(Qt.WindowType.FramelessWindowHint)

        # self.setAttribute(Qt.WidgetAttribute.WA_NoSystemBackground, False)
        # self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint)  # 保留无边框设置，置顶

        # self.setWindowFlags(Qt.WindowType.FramelessWindowHint)  # 无边框设置
        # self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)  # 取消注释，启用透明背景
        self.setupUi(self)
        self.setParent(parent)

        # self.show()

    def set_music_name(self, music_name: str):
        # 设置音乐名称
        self.music_name_lab.setText(music_name)
        return

    def set_artist_name(self, artist_name: str):
        # 设置歌手名
        self.artist_lab.setText(artist_name)
        return

    def set_img(self, img_path: str):
        # 设置图片
        self.img_btn.setStyleSheet(f'''border-image: url({img_path});''')
        return

    def set_music_id(self, music_id: str):
        # 设置id
        self.img_btn.setProperty('music_id', music_id)
        self.music_name_lab.setProperty('music_id', music_id)
        self.play_btn.setProperty('music_id', music_id)
        return

    def set_vip(self):
        # 设置vip按钮
        self.vip_btn.setStyleSheet('''
        border-image: url(:/music/ui/tools/resource/icon/music/cloud_vip.png);
        ''')
        return

    def set_btn_play(self):
        # 设置按钮图标播放
        self.play_btn.setStyleSheet(f'''border-image: url(:/play/ui/tools/resource/icon/play/play.png);''')
        return

    def set_btn_pause(self):
        # 设置按钮图标暂停
        self.play_btn.setStyleSheet(f'''border-image: url(:/play/ui/tools/resource/icon/play/pause.png);''')
        return




if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MusicItem(None)

    window.show()
    sys.exit(app.exec())
