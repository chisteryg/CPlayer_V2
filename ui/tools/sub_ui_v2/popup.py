# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'popup.ui'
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
from PySide6.QtWidgets import (QApplication, QButtonGroup, QHBoxLayout, QLabel,
    QPushButton, QSizePolicy, QSpacerItem, QVBoxLayout,
    QWidget)

from ui.tools.base.movewidget import MoveWidget

class Ui_popup(object):
    def setupUi(self, popup):
        if not popup.objectName():
            popup.setObjectName(u"popup")
        popup.resize(340, 440)
        popup.setMinimumSize(QSize(340, 440))
        popup.setMaximumSize(QSize(340, 440))
        popup.setStyleSheet(u"")
        self.verticalLayout = QVBoxLayout(popup)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(5, 5, 5, 5)
        self.popup_widget = QWidget(popup)
        self.popup_widget.setObjectName(u"popup_widget")
        self.popup_widget.setStyleSheet(u"*{\n"
"	/*border: 2px solid white;*/\n"
"	font-family: ZCOOL KuaiLe;\n"
"	color: #2C8FE6;\n"
"}\n"
"QPushButton[title]{\n"
"	/*\u72b6\u6001\u680f\u6309\u94ae*/\n"
"	border-radius: 10px;\n"
"	background: rgba(255, 255, 255, 0.3);\n"
"}\n"
"QPushButton[title]:hover{\n"
"	/*\u72b6\u6001\u680f\u6309\u94ae\u60ac\u505c*/\n"
"	margin: 1px;\n"
"	background: rgba(255, 255, 255, 0.5);\n"
"}\n"
"QPushButton[title]:pressed{\n"
"	/*\u72b6\u6001\u680f\u6309\u94ae\u6309\u538b*/\n"
"	background: rgba(255, 255, 255, 0.2);\n"
"}\n"
"#popup_widget{\n"
"	background: #BCCFE8;\n"
"	border-radius: 15px;\n"
"}\n"
"\n"
"#move_widget{\n"
"	/*\u62d6\u62fd\u533a\u57df*/\n"
"	border-top-left-radius: 10px;\n"
"	border-top-right-radius: 10px;\n"
"	border: none;\n"
"	background-color: #6A97C4;\n"
"}\n"
"#title_lab{\n"
"	color: white;\n"
"	font-size: 16px;\n"
"	font-weight: 800;\n"
"}\n"
"#info_lab{\n"
"	padding-left: 10px;\n"
"	padding-right: 10px;\n"
"	padding: 5px 15px 5px 15px; \n"
"	font-size: 17px;\n"
"	font-weight: 700;\n"
"}\n"
"\n"
""
                        "QPushButton[page]{\n"
"	background: rgba(44, 143, 230, 0.2);\n"
"	border-radius: 7px;\n"
"	font-size: 17px;\n"
"	font-weight: 700px;\n"
"}\n"
"QPushButton[page]:hover{\n"
"	background: rgba(44, 143, 230, 0.4);\n"
"}\n"
"QPushButton[page]:pressed{\n"
"	background: rgba(44, 143, 230, 0.7);\n"
"	color: white;\n"
"}\n"
"")
        self.verticalLayout_2 = QVBoxLayout(self.popup_widget)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.move_widget = MoveWidget(self.popup_widget)
        self.move_widget.setObjectName(u"move_widget")
        self.move_widget.setMinimumSize(QSize(0, 46))
        self.move_widget.setMaximumSize(QSize(16777215, 46))
        self.horizontalLayout = QHBoxLayout(self.move_widget)
        self.horizontalLayout.setSpacing(9)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(15, -1, 15, -1)
        self.title_lab = QLabel(self.move_widget)
        self.title_lab.setObjectName(u"title_lab")
        self.title_lab.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout.addWidget(self.title_lab)

        self.horizontalSpacer = QSpacerItem(664, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)

        self.close_btn = QPushButton(self.move_widget)
        self.close_btn.setObjectName(u"close_btn")
        self.close_btn.setMinimumSize(QSize(30, 30))
        self.close_btn.setMaximumSize(QSize(30, 30))

        self.horizontalLayout.addWidget(self.close_btn)


        self.verticalLayout_2.addWidget(self.move_widget)

        self.info_lab = QLabel(self.popup_widget)
        self.info_lab.setObjectName(u"info_lab")
        self.info_lab.setMaximumSize(QSize(16777215, 16777215))
        self.info_lab.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)
        self.info_lab.setWordWrap(True)

        self.verticalLayout_2.addWidget(self.info_lab)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setSpacing(35)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(-1, 20, -1, 20)
        self.horizontalSpacer_4 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_3.addItem(self.horizontalSpacer_4)

        self.ok_btn = QPushButton(self.popup_widget)
        self.page_buttonGroup = QButtonGroup(popup)
        self.page_buttonGroup.setObjectName(u"page_buttonGroup")
        self.page_buttonGroup.addButton(self.ok_btn)
        self.ok_btn.setObjectName(u"ok_btn")
        self.ok_btn.setMinimumSize(QSize(100, 32))
        self.ok_btn.setMaximumSize(QSize(100, 32))
        self.ok_btn.setCheckable(True)

        self.horizontalLayout_3.addWidget(self.ok_btn)

        self.horizontalSpacer_5 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_3.addItem(self.horizontalSpacer_5)


        self.verticalLayout_2.addLayout(self.horizontalLayout_3)

        self.verticalLayout_2.setStretch(1, 1)

        self.verticalLayout.addWidget(self.popup_widget)


        self.retranslateUi(popup)
        self.close_btn.clicked.connect(popup.close)

        QMetaObject.connectSlotsByName(popup)
    # setupUi

    def retranslateUi(self, popup):
        popup.setWindowTitle(QCoreApplication.translate("popup", u"Form", None))
        self.title_lab.setText("")
        self.close_btn.setText("")
        self.close_btn.setProperty("title", QCoreApplication.translate("popup", u"0", None))
        self.info_lab.setText("")
        self.ok_btn.setText(QCoreApplication.translate("popup", u"\u786e\u5b9a", None))
        self.ok_btn.setProperty("page", QCoreApplication.translate("popup", u"0", None))
    # retranslateUi

