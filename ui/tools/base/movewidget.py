from PySide6.QtCore import Qt
from PySide6.QtWidgets import QWidget, QApplication


class MoveWidget(QWidget):
    # 移动widget，当该控件被点击时，如果存在父控件，则移动父控件
    def __init__(self, *args, **kwargs):
        super(MoveWidget, self).__init__(*args, **kwargs)
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.pos_x = -1
        self.pos_y = -1

        # self.show()

    def mousePressEvent(self, event):
        # 记录点击时xy位置
        self.pos_x = event.x()
        self.pos_y = event.y()
        self._press = True
        return super().mousePressEvent(event)
    
    def moveEvent(self, event):
        return super().moveEvent(event)

    def mouseMoveEvent(self, event):
        # 移动，原本xy + 移动的距离
        if self.parent().parent() != None and self.pos_x != -1 and self.pos_y != -1 and self._press:
            x = self.parent().parent().x() + event.x() - self.pos_x
            y = self.parent().parent().y() + event.y() - self.pos_y
            self.parent().parent().move(x, y)
            return super().mouseMoveEvent(event)
        else:
            if self.parent() != None and self.pos_x != -1 and self.pos_y != -1 and self._press:
                x = self.parent().x() + event.x() - self.pos_x
                y = self.parent().y() + event.y() - self.pos_y
                self.parent().move(x, y)
                return super().mouseMoveEvent(event)
        # return super().mouseMoveEvent(event)

    def mouseReleaseEvent(self, event):
        # 鼠标松开时重置xy
        self.pos_x = -1
        self.pos_y = -1

        if self.parent().parent() and self.parent().parent().pos().y() < 0:
            x = self.parent().parent().pos().x()
            y = 0
            self.parent().parent().move(x, y)
            return super().mouseReleaseEvent(event)

        return super().mouseReleaseEvent(event)

if __name__ == '__main__':
    app = QApplication([])
    window = QWidget()
    window.setWindowFlags(Qt.WindowType.FramelessWindowHint)
    window.resize(800, 600)
    window2 = MoveWidget(window)
    window2.setStyleSheet('background-color: rgb(255, 255, 255);')
    window2.resize(1800, 40)
    window.show()
    app.exec()