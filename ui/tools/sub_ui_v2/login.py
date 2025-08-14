# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'login.ui'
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
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QSizePolicy, QSpacerItem, QVBoxLayout,
    QWidget)

from ui.tools.base.movewidget import MoveWidget
import resource_rc

class Ui_login(object):
    def setupUi(self, login):
        if not login.objectName():
            login.setObjectName(u"login")
        login.resize(350, 500)
        login.setMinimumSize(QSize(350, 500))
        login.setMaximumSize(QSize(350, 500))
        login.setStyleSheet(u"")
        self.verticalLayout = QVBoxLayout(login)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.login_widget = QWidget(login)
        self.login_widget.setObjectName(u"login_widget")
        self.login_widget.setStyleSheet(u"*{\n"
"	border: none;\n"
"	font-family: ZCOOL KuaiLe;\n"
"	color: #1E88E5;\n"
"}\n"
"#login_widget{\n"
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
"	font-size: 25px;\n"
"	font-weight: 700;\n"
"}\n"
"#phone_num_lab,#captcha_lab{\n"
"	/*\u624b\u673a\u53f7\u3001\u9a8c\u8bc1\u7801\u6807\u7b7e*/\n"
"	font-size: 16px;\n"
"	color: #5E7EAD;\n"
"}\n"
"#phone_num_lineEdit,#captcha_lineEdit{\n"
"	/*\u624b\u673a\u53f7\u3001\u9a8c\u8bc1\u7801\u8f93\u5165\u6846*/\n"
"	font-size: 17px;\n"
"	padding-left: 5px;\n"
"	border-radius: 7px;\n"
"	color: #C94DAA;\n"
"}\n"
"#phone_num_lineEdit:focus,#captcha_lineEdit:focus{\n"
"	/*\u624b"
                        "\u673a\u53f7\u3001\u9a8c\u8bc1\u7801\u8f93\u5165\u6846*/\n"
"	background-color: #C2C6CC;\n"
"}\n"
"\n"
"\n"
"#get_captcha_btn{\n"
"	/*\u83b7\u53d6\u9a8c\u8bc1\u7801\u6309\u94ae*/\n"
"	font-size: 14px;\n"
"	border-radius: 5px;\n"
"	background-color: rgba(86, 151, 184, 0.3);\n"
"}\n"
"#get_captcha_btn:hover{\n"
"	/*\u83b7\u53d6\u9a8c\u8bc1\u7801\u6309\u94ae\uff0c\u60ac\u505c*/\n"
"	color: white;\n"
"	background-color: rgba(86, 151, 184, 0.5);\n"
"}\n"
"#get_captcha_btn:pressed{\n"
"	/*\u83b7\u53d6\u9a8c\u8bc1\u7801\u6309\u94ae\uff0c\u6309\u538b*/\n"
"	font-size: 14px;\n"
"	border-radius: 5px;\n"
"	background-color: rgba(86, 151, 184, 0.7);\n"
"}\n"
"#msg_lab{\n"
"	font-size: 16px;\n"
"	font-weight: 700;\n"
"	color: #E8313D;\n"
"}\n"
"\n"
"#login_btn{\n"
"	/*\u767b\u5f55\u6309\u94ae*/\n"
"	border-radius: 20px;\n"
"	font-size: 19px;\n"
"	background-color: rgba(147, 189, 219, 0.4);\n"
"}\n"
"#login_btn:hover{\n"
"	/*\u767b\u5f55\u6309\u94ae\u60ac\u505c*/\n"
"	color: white;\n"
"	background-color: rgba(147, 189, 219,"
                        " 0.6);\n"
"}\n"
"#login_btn:pressed{\n"
"	/*\u767b\u5f55\u6309\u94ae\u60ac\u505c*/\n"
"	background-color: rgba(147, 189, 219, 0.8);\n"
"}\n"
"\n"
"#line{\n"
"	border: 2px solid #D8E0E6;\n"
"}")
        self.verticalLayout_3 = QVBoxLayout(self.login_widget)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.move_widget = MoveWidget(self.login_widget)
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


        self.verticalLayout_3.addWidget(self.move_widget)

        self.verticalSpacer = QSpacerItem(20, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.verticalLayout_3.addItem(self.verticalSpacer)

        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.horizontalSpacer_6 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_7.addItem(self.horizontalSpacer_6)

        self.login_lab = QLabel(self.login_widget)
        self.login_lab.setObjectName(u"login_lab")
        self.login_lab.setMinimumSize(QSize(200, 35))
        self.login_lab.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_7.addWidget(self.login_lab)

        self.horizontalSpacer_7 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_7.addItem(self.horizontalSpacer_7)


        self.verticalLayout_3.addLayout(self.horizontalLayout_7)

        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_3.addItem(self.verticalSpacer_2)

        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.horizontalSpacer_4 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_6.addItem(self.horizontalSpacer_4)

        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setSpacing(8)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.phone_num_lab = QLabel(self.login_widget)
        self.phone_num_lab.setObjectName(u"phone_num_lab")
        self.phone_num_lab.setMinimumSize(QSize(100, 20))
        self.phone_num_lab.setMaximumSize(QSize(16777215, 20))
        self.phone_num_lab.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_2.addWidget(self.phone_num_lab)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer_2)


        self.verticalLayout_2.addLayout(self.horizontalLayout_2)

        self.phone_num_lineEdit = QLineEdit(self.login_widget)
        self.phone_num_lineEdit.setObjectName(u"phone_num_lineEdit")
        self.phone_num_lineEdit.setMinimumSize(QSize(200, 35))
        self.phone_num_lineEdit.setMaximumSize(QSize(600, 35))
        self.phone_num_lineEdit.setMaxLength(11)

        self.verticalLayout_2.addWidget(self.phone_num_lineEdit)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.captcha_lab = QLabel(self.login_widget)
        self.captcha_lab.setObjectName(u"captcha_lab")
        self.captcha_lab.setMinimumSize(QSize(100, 20))
        self.captcha_lab.setMaximumSize(QSize(100, 20))
        self.captcha_lab.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_3.addWidget(self.captcha_lab)

        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_3.addItem(self.horizontalSpacer_3)


        self.verticalLayout_2.addLayout(self.horizontalLayout_3)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.captcha_lineEdit = QLineEdit(self.login_widget)
        self.captcha_lineEdit.setObjectName(u"captcha_lineEdit")
        self.captcha_lineEdit.setMinimumSize(QSize(90, 35))
        self.captcha_lineEdit.setMaximumSize(QSize(150, 35))
        self.captcha_lineEdit.setMaxLength(4)

        self.horizontalLayout_4.addWidget(self.captcha_lineEdit)

        self.get_captcha_btn = QPushButton(self.login_widget)
        self.get_captcha_btn.setObjectName(u"get_captcha_btn")
        self.get_captcha_btn.setMinimumSize(QSize(85, 35))
        self.get_captcha_btn.setMaximumSize(QSize(85, 35))

        self.horizontalLayout_4.addWidget(self.get_captcha_btn)


        self.verticalLayout_2.addLayout(self.horizontalLayout_4)


        self.horizontalLayout_6.addLayout(self.verticalLayout_2)

        self.horizontalSpacer_5 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_6.addItem(self.horizontalSpacer_5)


        self.verticalLayout_3.addLayout(self.horizontalLayout_6)

        self.verticalSpacer_4 = QSpacerItem(20, 39, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_3.addItem(self.verticalSpacer_4)

        self.msg_lab = QLabel(self.login_widget)
        self.msg_lab.setObjectName(u"msg_lab")
        self.msg_lab.setMinimumSize(QSize(200, 35))
        self.msg_lab.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_3.addWidget(self.msg_lab)

        self.verticalSpacer_5 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_3.addItem(self.verticalSpacer_5)

        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.horizontalSpacer_8 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_5.addItem(self.horizontalSpacer_8)

        self.login_btn = QPushButton(self.login_widget)
        self.login_btn.setObjectName(u"login_btn")
        self.login_btn.setMinimumSize(QSize(150, 40))

        self.horizontalLayout_5.addWidget(self.login_btn)

        self.horizontalSpacer_9 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_5.addItem(self.horizontalSpacer_9)


        self.verticalLayout_3.addLayout(self.horizontalLayout_5)

        self.verticalSpacer_3 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_3.addItem(self.verticalSpacer_3)

        self.move_widget.raise_()
        self.msg_lab.raise_()

        self.verticalLayout.addWidget(self.login_widget)


        self.retranslateUi(login)
        self.close_btn.clicked.connect(login.close)

        QMetaObject.connectSlotsByName(login)
    # setupUi

    def retranslateUi(self, login):
        login.setWindowTitle(QCoreApplication.translate("login", u"Form", None))
        self.close_btn.setText("")
        self.login_lab.setText(QCoreApplication.translate("login", u"\u9a8c\u8bc1\u7801\u767b\u5f55", None))
        self.phone_num_lab.setText(QCoreApplication.translate("login", u"\u624b\u673a\u53f7", None))
        self.phone_num_lineEdit.setText("")
        self.captcha_lab.setText(QCoreApplication.translate("login", u"\u9a8c\u8bc1\u7801", None))
        self.captcha_lineEdit.setText("")
        self.get_captcha_btn.setText(QCoreApplication.translate("login", u"\u83b7\u53d6\u9a8c\u8bc1\u7801", None))
        self.msg_lab.setText("")
        self.login_btn.setText(QCoreApplication.translate("login", u"\u767b\u5f55", None))
    # retranslateUi

