# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'lrc_item.ui'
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
from PySide6.QtWidgets import (QApplication, QLabel, QSizePolicy, QVBoxLayout,
    QWidget)

class Ui_lrc(object):
    def setupUi(self, lrc):
        if not lrc.objectName():
            lrc.setObjectName(u"lrc")
        lrc.resize(620, 50)
        lrc.setMinimumSize(QSize(500, 50))
        lrc.setStyleSheet(u"*{\n"
"	background: transparent;\n"
"	border: none;\n"
"	font-family: ZCOOL KuaiLe;\n"
"	font-size: 20px;\n"
"	font-weight: 800;\n"
"	color: #1389F0; /*\u9ad8\u4eae*/\n"
"	font-size: 18px;\n"
"	font-weight: 700;\n"
"	color: #97C2E8;\n"
"}")
        self.verticalLayout = QVBoxLayout(lrc)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(3, 3, 3, 3)
        self.lrc_lab = QLabel(lrc)
        self.lrc_lab.setObjectName(u"lrc_lab")
        self.lrc_lab.setMinimumSize(QSize(400, 40))
        self.lrc_lab.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lrc_lab.setWordWrap(True)

        self.verticalLayout.addWidget(self.lrc_lab)


        self.retranslateUi(lrc)

        QMetaObject.connectSlotsByName(lrc)
    # setupUi

    def retranslateUi(self, lrc):
        lrc.setWindowTitle(QCoreApplication.translate("lrc", u"Form", None))
        self.lrc_lab.setText("")
    # retranslateUi

