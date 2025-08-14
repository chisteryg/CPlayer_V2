import sys
from pprint import pprint

from PySide6.QtCore import Qt, QObject, QTimer, Slot, Signal
from PySide6.QtGui import QMouseEvent, QIcon
from PySide6.QtWidgets import QWidget, QDialog, QApplication

from ui.tools.sub_ui_v2.mini import Ui_mini
from ui.tools.base.musictimeslider import MusicTimeSlider


class MiniPage(QWidget, Ui_mini):
    mini_page_close = Signal()
    mini_page_play = Signal()
    mini_page_play_at = Signal(int)

    def __init__(self):
        super().__init__()
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint)  # 无边框设置
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)  # 取消注释，启用透明背景
        self.setupUi(self)

        path = './ui/tools/resource/icon/page/subpage_2.png'
        icon = QIcon(path)
        self.setWindowIcon(icon)
        self.setWindowTitle('CPlayer_V2_Mini')
        self.show()

        return

    def close(self):
        self.mini_page_close.emit()
        super().close()
        return

    def set_lrc(self, lrc: str):
        # 设置歌词
        self.lyric_lab.setText(lrc)
        return

    def set_time(self, time: str):
        # 设置时间标签
        self.duration_now_lab.setText(time)
        return

    def set_music_time_slider_maximum(self, maximum: int):
        # 设置进度滑条最大值
        self.music_time_slider.setMaximum(maximum)
        return

    def set_music_time_slider_value(self, value: int):
        # 设置进度滑条最大值
        self.music_time_slider.setValue(value)
        return

    def set_paly_icon(self):
        # 将播放按钮图标设置为播放
        self.play_btn.setStyleSheet('''border-image: url(:/play/ui/tools/resource/icon/play/play.png);''')
        return

    def set_pause_icon(self):
        self.play_btn.setStyleSheet('''border-image: url(:/play/ui/tools/resource/icon/play/pause.png);''')
        return

    @Slot()
    def on_play_btn_clicked(self):
        # 播放按钮点击信号
        self.mini_page_play.emit()
        return

    @Slot()
    def on_music_time_slider_sliderReleased(self):
        # 进度条被拖动
        val = self.music_time_slider.value()
        self.mini_page_play_at.emit(val)
        return

    # def mousePressEvent(self, event: QMouseEvent):
    #     event.accept()
    #     super().mousePressEvent(event)
    #     return


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MiniPage()

    window.show()
    sys.exit(app.exec())
