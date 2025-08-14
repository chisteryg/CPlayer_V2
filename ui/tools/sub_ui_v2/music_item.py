# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'music_item.ui'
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

from ui.tools.base.idbutton import IdButton
import resource_rc

class Ui_music_item(object):
    def setupUi(self, music_item):
        if not music_item.objectName():
            music_item.setObjectName(u"music_item")
        music_item.resize(888, 55)
        music_item.setMinimumSize(QSize(800, 55))
        music_item.setMaximumSize(QSize(16777215, 55))
        music_item.setStyleSheet(u"*{\n"
"	background: transparent;\n"
"	border: 2px solid white;\n"
"	border: none;\n"
"	font-family: ZCOOL KuaiLe;\n"
"	color: #2C8FE6;\n"
"}\n"
"[music_item]{\n"
"	border-radius: 10px;\n"
"}\n"
"[music_item]:hover{\n"
"	background: rgba(255, 255, 255, 0.4);\n"
"}\n"
"\n"
"#vip_btn{\n"
"	/*vip\u56fe\u6807*/\n"
"	border-radius: 5px;\n"
"}\n"
"\n"
"#play_btn{\n"
"	border-image: url(:/play/ui/tools/resource/icon/play/play.png);\n"
"}\n"
"#play_btn:hover{\n"
"	margin: 1px;\n"
"}\n"
"#play_btn:pressed{\n"
"	margin: 2px;\n"
"}\n"
"\n"
"#music_name_lab{\n"
"	/*\u97f3\u4e50\u540d\u6807\u7b7e*/\n"
"	font-size: 16px;\n"
"	font-weight: 800;\n"
"}\n"
"#artist_lab{\n"
"	/*\u6b4c\u624b\u6807\u7b7e*/\n"
"	font-size: 13px;\n"
"	font-weight: 600;\n"
"	color: #67A8E0;\n"
"	padding-left: 25px;\n"
"}\n"
"#count_lab{\n"
"	/*\u6b4c\u624b\u6807\u7b7e*/\n"
"	font-size: 16px;\n"
"	font-weight: 800;\n"
"}")
        self.horizontalLayout_2 = QHBoxLayout(music_item)
        self.horizontalLayout_2.setSpacing(15)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(15, 3, 15, 3)
        self.count_lab = QLabel(music_item)
        self.count_lab.setObjectName(u"count_lab")
        self.count_lab.setMinimumSize(QSize(40, 30))
        self.count_lab.setMaximumSize(QSize(40, 30))
        self.count_lab.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_2.addWidget(self.count_lab)

        self.img_btn = QPushButton(music_item)
        self.img_btn.setObjectName(u"img_btn")
        self.img_btn.setMinimumSize(QSize(35, 35))
        self.img_btn.setMaximumSize(QSize(35, 35))

        self.horizontalLayout_2.addWidget(self.img_btn)

        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setSpacing(3)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setSpacing(7)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.vip_btn = QPushButton(music_item)
        self.vip_btn.setObjectName(u"vip_btn")
        self.vip_btn.setMinimumSize(QSize(17, 17))
        self.vip_btn.setMaximumSize(QSize(17, 17))

        self.horizontalLayout.addWidget(self.vip_btn)

        self.music_name_lab = QLabel(music_item)
        self.music_name_lab.setObjectName(u"music_name_lab")
        self.music_name_lab.setMinimumSize(QSize(500, 25))
        self.music_name_lab.setMaximumSize(QSize(350, 25))

        self.horizontalLayout.addWidget(self.music_name_lab)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.artist_lab = QLabel(music_item)
        self.artist_lab.setObjectName(u"artist_lab")
        self.artist_lab.setMinimumSize(QSize(0, 20))
        self.artist_lab.setMaximumSize(QSize(16777215, 20))

        self.verticalLayout.addWidget(self.artist_lab)


        self.horizontalLayout_2.addLayout(self.verticalLayout)

        self.horizontalSpacer = QSpacerItem(209, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer)

        self.play_btn = IdButton(music_item)
        self.play_btn.setObjectName(u"play_btn")
        self.play_btn.setMinimumSize(QSize(22, 22))
        self.play_btn.setMaximumSize(QSize(22, 22))

        self.horizontalLayout_2.addWidget(self.play_btn)


        self.retranslateUi(music_item)

        QMetaObject.connectSlotsByName(music_item)
    # setupUi

    def retranslateUi(self, music_item):
        music_item.setWindowTitle(QCoreApplication.translate("music_item", u"Form", None))
        music_item.setProperty("music_item", QCoreApplication.translate("music_item", u"-1", None))
        self.count_lab.setText("")
        self.img_btn.setText("")
        self.img_btn.setProperty("btn", QCoreApplication.translate("music_item", u"-1", None))
        self.vip_btn.setText("")
        self.music_name_lab.setText("")
        self.artist_lab.setText("")
        self.play_btn.setText("")
        self.play_btn.setProperty("btn", QCoreApplication.translate("music_item", u"-1", None))
    # retranslateUi

