# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'mini.ui'
##
## Created by: Qt User Interface Compiler version 6.7.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QLabel, QPushButton,
    QSizePolicy, QSpacerItem, QVBoxLayout, QWidget)

from ui.tools.base.movewidget import MoveWidget
from ui.tools.base.musictimeslider import MusicTimeSlider
import resource_rc

class Ui_mini(object):
    def setupUi(self, mini):
        if not mini.objectName():
            mini.setObjectName(u"mini")
        mini.resize(400, 180)
        mini.setMinimumSize(QSize(400, 180))
        mini.setMaximumSize(QSize(400, 180))
        mini.setStyleSheet(u"")
        self.verticalLayout = QVBoxLayout(mini)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.mini_widget = MoveWidget(mini)
        self.mini_widget.setObjectName(u"mini_widget")
        self.mini_widget.setStyleSheet(u"*{\n"
"	border: none;\n"
"	/*border: 2px solid white;*/\n"
"	font-family: ZCOOL KuaiLe;\n"
"	color: #1E88E5;\n"
"}\n"
"#mini_widget{\n"
"	background: rgba(125, 147, 181, 0.4);\n"
"	border-radius: 10px;\n"
"}\n"
"#move_widget{\n"
"	/*\u62d6\u62fd\u533a\u57df*/\n"
"	border-top-left-radius: 10px;\n"
"	border-top-right-radius: 10px;\n"
"	border: none;\n"
"	background-color: #B8C7D4;\n"
"}\n"
"#close_btn {\n"
"	border-image: url(:/title/ui/tools/resource/icon/title/close.png);\n"
"}\n"
"#play_btn {\n"
"	border-image: url(:/play/ui/tools/resource/icon/play/play.png);\n"
"}\n"
"[btn]:hover{\n"
"	margin: 1px;\n"
"}\n"
"[btn]:pressed{\n"
"	margin: 2px;\n"
"}\n"
"\n"
"#lyric_lab{\n"
"	/*\u767b\u5f55\u6807\u7b7e*/\n"
"	font-size: 20px;\n"
"	font-weight: 700;\n"
"}\n"
"\n"
"\n"
"/*\u8fdb\u5ea6\u6ed1\u52a8\u6761*/\n"
"QSlider#music_time_slider{\n"
"	margin: 3px;\n"
"	border: none;\n"
"}\n"
"QSlider#music_time_slider::groove \n"
"{\n"
"	border: none;\n"
"	padding-left: -2px;\n"
"	padding-right: -2px; \n"
"	background:white;"
                        "\n"
"	height:6px;\n"
"	border-radius: 3px;\n"
"}\n"
"\n"
"QSlider#music_time_slider::sub-page \n"
"{\n"
"	background-color: #63A5DB;\n"
"	border-radius: 3px;\n"
"}\n"
"\n"
"QSlider#music_time_slider::add-page \n"
"{\n"
"	background-color: #8DBAE0;\n"
"	border-radius: 3px;\n"
"}\n"
"\n"
"QSlider#music_time_slider::handle    \n"
"{\n"
"	height: 10px;  \n"
"	width: 10px;\n"
"	border-radius: 5px;\n"
"	background: #2C8FE6;\n"
"	margin-top: -2px;\n"
"	margin-bottom: -2px;\n"
"}\n"
"QSlider#music_time_slider::handle:hover\n"
"{\n"
"	background: white;\n"
"}\n"
"/*\u8fdb\u5ea6\u6ed1\u52a8\u6761*/\n"
"\n"
"\n"
"/*\u65f6\u95f4\u6807\u7b7e*/\n"
"[duration]{\n"
"	font-size: 16px;\n"
"	font-weight: 700;\n"
"}")
        self.verticalLayout_2 = QVBoxLayout(self.mini_widget)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(5, -1, -1, 5)
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(-1, 5, 10, -1)
        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)

        self.close_btn = QPushButton(self.mini_widget)
        self.close_btn.setObjectName(u"close_btn")
        self.close_btn.setMinimumSize(QSize(18, 18))
        self.close_btn.setMaximumSize(QSize(18, 18))

        self.horizontalLayout.addWidget(self.close_btn)


        self.verticalLayout_2.addLayout(self.horizontalLayout)

        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.horizontalSpacer_6 = QSpacerItem(10, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_7.addItem(self.horizontalSpacer_6)

        self.lyric_lab = QLabel(self.mini_widget)
        self.lyric_lab.setObjectName(u"lyric_lab")
        self.lyric_lab.setMinimumSize(QSize(300, 50))
        self.lyric_lab.setAlignment(Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)
        self.lyric_lab.setWordWrap(True)

        self.horizontalLayout_7.addWidget(self.lyric_lab)

        self.horizontalSpacer_7 = QSpacerItem(10, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_7.addItem(self.horizontalSpacer_7)

        self.horizontalLayout_7.setStretch(1, 1)

        self.verticalLayout_2.addLayout(self.horizontalLayout_7)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setSpacing(15)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(45, -1, 10, 5)
        self.play_btn = QPushButton(self.mini_widget)
        self.play_btn.setObjectName(u"play_btn")
        self.play_btn.setMinimumSize(QSize(22, 22))
        self.play_btn.setMaximumSize(QSize(22, 22))

        self.horizontalLayout_2.addWidget(self.play_btn)

        self.music_time_slider = MusicTimeSlider(self.mini_widget)
        self.music_time_slider.setObjectName(u"music_time_slider")
        self.music_time_slider.setMinimumSize(QSize(150, 30))
        self.music_time_slider.setValue(10)
        self.music_time_slider.setOrientation(Qt.Orientation.Horizontal)

        self.horizontalLayout_2.addWidget(self.music_time_slider)

        self.duration_now_lab = QLabel(self.mini_widget)
        self.duration_now_lab.setObjectName(u"duration_now_lab")
        self.duration_now_lab.setMinimumSize(QSize(70, 30))
        self.duration_now_lab.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_2.addWidget(self.duration_now_lab)


        self.verticalLayout_2.addLayout(self.horizontalLayout_2)

        self.verticalLayout_2.setStretch(1, 1)

        self.verticalLayout.addWidget(self.mini_widget)


        self.retranslateUi(mini)
        self.close_btn.clicked.connect(mini.close)

        QMetaObject.connectSlotsByName(mini)
    # setupUi

    def retranslateUi(self, mini):
        mini.setWindowTitle(QCoreApplication.translate("mini", u"Form", None))
        self.close_btn.setText("")
        self.close_btn.setProperty("btn", QCoreApplication.translate("mini", u"0", None))
        self.lyric_lab.setText(QCoreApplication.translate("mini", u"\u6b4c\u8bcd", None))
        self.lyric_lab.setProperty("lyric", QCoreApplication.translate("mini", u"0", None))
        self.play_btn.setText("")
        self.play_btn.setProperty("btn", QCoreApplication.translate("mini", u"0", None))
        self.duration_now_lab.setText(QCoreApplication.translate("mini", u"0:0", None))
        self.duration_now_lab.setProperty("duration", QCoreApplication.translate("mini", u"0", None))
    # retranslateUi

