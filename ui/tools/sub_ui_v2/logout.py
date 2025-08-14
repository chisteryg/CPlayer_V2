# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'logout.ui'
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
import resource_rc

class Ui_logout(object):
    def setupUi(self, logout):
        if not logout.objectName():
            logout.setObjectName(u"logout")
        logout.resize(350, 500)
        logout.setMinimumSize(QSize(350, 500))
        logout.setMaximumSize(QSize(350, 500))
        logout.setStyleSheet(u"")
        self.verticalLayout = QVBoxLayout(logout)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.logout_widget = QWidget(logout)
        self.logout_widget.setObjectName(u"logout_widget")
        self.logout_widget.setStyleSheet(u"*{\n"
"	border: none;\n"
"	font-family: ZCOOL KuaiLe;\n"
"	color: #1E88E5;\n"
"}\n"
"#logout_widget{\n"
"	background-color: #D8E0E6;\n"
"	border-radius: 10px;\n"
"}\n"
"#move_widget{\n"
"	/*\u62d6\u62fd\u533a\u57df*/\n"
"	border-top-left-radius: 10px;\n"
"	border-top-right-radius: 10px;\n"
"	border: none;\n"
"	background-color: #6A97C4;\n"
"}\n"
"#close_btn{\n"
"	border-image: url(:/title/ui/tools/resource/icon/title/close.png);\n"
"}\n"
"#close_btn:hover{\n"
"	margin: 2px;\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"#login_lab{\n"
"	/*\u767b\u5f55\u6807\u7b7e*/\n"
"	font-size: 23px;\n"
"	font-weight: 700;\n"
"}\n"
"#user_img_btn{\n"
"	border-radius: 15px;\n"
"	background-color: rgba(255, 255, 255, 0.6);\n"
"}\n"
"\n"
"#msg_lab{\n"
"	/*\u9519\u8bef\u63d0\u793a\u6807\u7b7e*/\n"
"	font-size: 16px;\n"
"	font-weight: 700;\n"
"	color: #E8313D;\n"
"}\n"
"\n"
"#logout_btn{\n"
"	/*\u83b7\u53d6\u9a8c\u8bc1\u7801\u6309\u94ae*/\n"
"	font-size: 14px;\n"
"	border-radius: 5px;\n"
"	background-color: rgba(86, 151, 184, 0.3);\n"
"}\n"
"#lo"
                        "gout_btn:hover{\n"
"	/*\u83b7\u53d6\u9a8c\u8bc1\u7801\u6309\u94ae\uff0c\u60ac\u505c*/\n"
"	color: white;\n"
"	background-color: rgba(86, 151, 184, 0.5);\n"
"}\n"
"#logout_btn:pressed{\n"
"	/*\u83b7\u53d6\u9a8c\u8bc1\u7801\u6309\u94ae\uff0c\u6309\u538b*/\n"
"	font-size: 14px;\n"
"	border-radius: 5px;\n"
"	background-color: rgba(86, 151, 184, 0.7);\n"
"}\n"
"")
        self.verticalLayout_2 = QVBoxLayout(self.logout_widget)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.move_widget = MoveWidget(self.logout_widget)
        self.move_widget.setObjectName(u"move_widget")
        self.move_widget.setMinimumSize(QSize(0, 40))
        self.horizontalLayout = QHBoxLayout(self.move_widget)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(7, 7, 15, 7)
        self.horizontalSpacer = QSpacerItem(261, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)

        self.close_btn = QPushButton(self.move_widget)
        self.close_btn.setObjectName(u"close_btn")
        self.close_btn.setMinimumSize(QSize(19, 19))
        self.close_btn.setMaximumSize(QSize(19, 19))

        self.horizontalLayout.addWidget(self.close_btn)


        self.verticalLayout_2.addWidget(self.move_widget)

        self.verticalSpacer = QSpacerItem(17, 17, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.verticalLayout_2.addItem(self.verticalSpacer)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalSpacer_6 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer_6)

        self.login_lab = QLabel(self.logout_widget)
        self.login_lab.setObjectName(u"login_lab")
        self.login_lab.setMinimumSize(QSize(200, 35))
        self.login_lab.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.login_lab.setWordWrap(True)

        self.horizontalLayout_2.addWidget(self.login_lab)

        self.horizontalSpacer_7 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer_7)


        self.verticalLayout_2.addLayout(self.horizontalLayout_2)

        self.verticalSpacer_2 = QSpacerItem(17, 30, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.verticalLayout_2.addItem(self.verticalSpacer_2)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_3.addItem(self.horizontalSpacer_2)

        self.user_img_btn = QPushButton(self.logout_widget)
        self.user_img_btn.setObjectName(u"user_img_btn")
        self.user_img_btn.setMinimumSize(QSize(100, 100))
        self.user_img_btn.setMaximumSize(QSize(100, 100))

        self.horizontalLayout_3.addWidget(self.user_img_btn)

        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_3.addItem(self.horizontalSpacer_3)


        self.verticalLayout_2.addLayout(self.horizontalLayout_3)

        self.verticalSpacer_4 = QSpacerItem(17, 111, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_2.addItem(self.verticalSpacer_4)

        self.msg_lab = QLabel(self.logout_widget)
        self.msg_lab.setObjectName(u"msg_lab")
        self.msg_lab.setMinimumSize(QSize(200, 35))
        self.msg_lab.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_2.addWidget(self.msg_lab)

        self.verticalSpacer_5 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_2.addItem(self.verticalSpacer_5)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalSpacer_4 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_4.addItem(self.horizontalSpacer_4)

        self.logout_btn = QPushButton(self.logout_widget)
        self.logout_btn.setObjectName(u"logout_btn")
        self.logout_btn.setMinimumSize(QSize(85, 35))
        self.logout_btn.setMaximumSize(QSize(85, 35))

        self.horizontalLayout_4.addWidget(self.logout_btn)

        self.horizontalSpacer_5 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_4.addItem(self.horizontalSpacer_5)


        self.verticalLayout_2.addLayout(self.horizontalLayout_4)

        self.verticalSpacer_3 = QSpacerItem(17, 50, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.verticalLayout_2.addItem(self.verticalSpacer_3)

        self.move_widget.raise_()
        self.msg_lab.raise_()

        self.verticalLayout.addWidget(self.logout_widget)


        self.retranslateUi(logout)
        self.close_btn.clicked.connect(logout.close)

        QMetaObject.connectSlotsByName(logout)
    # setupUi

    def retranslateUi(self, logout):
        logout.setWindowTitle(QCoreApplication.translate("logout", u"Form", None))
        self.close_btn.setText("")
        self.login_lab.setText(QCoreApplication.translate("logout", u"\u5f53\u524d\u7528\u6237\uff1a", None))
        self.user_img_btn.setText("")
        self.msg_lab.setText("")
        self.logout_btn.setText(QCoreApplication.translate("logout", u"\u767b\u51fa", None))
    # retranslateUi

