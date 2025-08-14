# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'playlist_item.ui'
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
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QSizePolicy, QSpacerItem,
    QVBoxLayout, QWidget)

from ui.tools.base.idbutton import IdButton
from ui.tools.base.idlabel import IdLabel

class Ui_playlist_item(object):
    def setupUi(self, playlist_item):
        if not playlist_item.objectName():
            playlist_item.setObjectName(u"playlist_item")
        playlist_item.resize(150, 250)
        playlist_item.setMinimumSize(QSize(150, 250))
        playlist_item.setMaximumSize(QSize(150, 16777215))
        playlist_item.setStyleSheet(u"*{\n"
"	background: transparent;\n"
"	border: 2px solid white;\n"
"	border: none;\n"
"	font-family: ZCOOL KuaiLe;\n"
"	color: #2C8FE6;\n"
"}\n"
"[playlist_item]{\n"
"	border-radius: 10px;\n"
"}\n"
"[playlist_item]:hover{\n"
"	background: rgba(255, 255, 255, 0.4);\n"
"}\n"
"\n"
"[btn]{\n"
"	border-radius: 10px;\n"
"	background: rgba(255, 255, 255, 0.2);\n"
"}\n"
"[btn]:hover{\n"
"	margin: 2px;\n"
"	background: rgba(255, 255, 255, 0.4);\n"
"}\n"
"\n"
"[btn]:pressed{\n"
"	background: rgba(255, 255, 255, 0.6);\n"
"}\n"
"\n"
"#playlist_name_lab{\n"
"	/*\u6b4c\u5355\u6807\u7b7e*/\n"
"	font-size: 16px;\n"
"	font-weight: 800;\n"
"	padding-left: 5px;\n"
"	padding-right:5px;\n"
"}\n"
"#playlist_name_lab:hover{\n"
"	/*\u6b4c\u5355\u6807\u7b7e*/\n"
"	color: #63A6E0;\n"
"}")
        self.verticalLayout = QVBoxLayout(playlist_item)
        self.verticalLayout.setSpacing(15)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(5, 15, 5, 15)
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)

        self.img_btn = IdButton(playlist_item)
        self.img_btn.setObjectName(u"img_btn")
        self.img_btn.setMinimumSize(QSize(100, 100))
        self.img_btn.setMaximumSize(QSize(100, 100))

        self.horizontalLayout.addWidget(self.img_btn)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer_2)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer_3)

        self.playlist_name_lab = IdLabel(playlist_item)
        self.playlist_name_lab.setObjectName(u"playlist_name_lab")
        self.playlist_name_lab.setMinimumSize(QSize(100, 80))
        self.playlist_name_lab.setMaximumSize(QSize(100, 16777215))
        self.playlist_name_lab.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.playlist_name_lab.setWordWrap(True)

        self.horizontalLayout_2.addWidget(self.playlist_name_lab)

        self.horizontalSpacer_4 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer_4)


        self.verticalLayout.addLayout(self.horizontalLayout_2)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)


        self.retranslateUi(playlist_item)

        QMetaObject.connectSlotsByName(playlist_item)
    # setupUi

    def retranslateUi(self, playlist_item):
        playlist_item.setWindowTitle(QCoreApplication.translate("playlist_item", u"Form", None))
        playlist_item.setProperty("playlist_item", QCoreApplication.translate("playlist_item", u"-1", None))
        self.img_btn.setText("")
        self.img_btn.setProperty("btn", QCoreApplication.translate("playlist_item", u"-1", None))
        self.playlist_name_lab.setText("")
    # retranslateUi

