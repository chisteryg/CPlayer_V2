import sys
from pprint import pprint

from PySide6.QtCore import Qt, QObject, Signal
from PySide6.QtWidgets import QWidget, QApplication

from ui.tools.sub_ui_v2.lrc_item import Ui_lrc
from ui.tools.sub_ui_v2.music_item import Ui_music_item


class LrcItem(QWidget, Ui_lrc):
    def __init__(self, parent: QObject = None):
        super().__init__()
        # self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground)
        # self.setWindowFlags(Qt.WindowType.FramelessWindowHint)

        # self.setAttribute(Qt.WidgetAttribute.WA_NoSystemBackground, False)
        # self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint)  # 保留无边框设置，置顶

        # self.setWindowFlags(Qt.WindowType.FramelessWindowHint)  # 无边框设置
        # self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)  # 取消注释，启用透明背景
        self.setupUi(self)
        self.setParent(parent)

        # self.show()

    def set_lrc(self, lrc: str):
        # 设置歌词
        self.lrc_lab.setText(lrc)
        return

    def get_lrc(self):
        # 返回歌词
        return self.lrc_lab.text()

    def set_highlight(self):
        # 设置高亮（当前歌词）
        self.setStyleSheet('''
        *{
            background: transparent;
            border: none;
            font-family: ZCOOL KuaiLe;
            font-size: 20px;
            font-weight: 800;
            color: #1389F0; /*高亮*/
        }
        ''')
        return

    def reset_highlight(self):
        # 取消高亮
        self.setStyleSheet('''
        *{
            background: transparent;
            border: none;
            font-family: ZCOOL KuaiLe;
            font-size: 18px;
            font-weight: 700;
            color: #97C2E8;
        }
        ''')
        return


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = LrcItem(None)

    window.show()
    sys.exit(app.exec())
