# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'settings.ui'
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
    QPlainTextEdit, QPushButton, QRadioButton, QScrollArea,
    QSizePolicy, QSpacerItem, QVBoxLayout, QWidget)

from ui.tools.base.idbutton import IdButton
from ui.tools.base.movewidget import MoveWidget
import resource_rc

class Ui_settings(object):
    def setupUi(self, settings):
        if not settings.objectName():
            settings.setObjectName(u"settings")
        settings.resize(350, 500)
        settings.setMinimumSize(QSize(350, 500))
        settings.setMaximumSize(QSize(350, 500))
        settings.setStyleSheet(u"")
        self.verticalLayout = QVBoxLayout(settings)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.settings_widget = QWidget(settings)
        self.settings_widget.setObjectName(u"settings_widget")
        self.settings_widget.setStyleSheet(u"*{\n"
"	border: none;\n"
"	font-family: ZCOOL KuaiLe;\n"
"	color: #1E88E5;\n"
"}\n"
"#settings_widget{\n"
"	background: #D8E0E6;\n"
"	border-radius: 10px;\n"
"}\n"
"#move_widget{\n"
"	/*\u62d6\u62fd\u533a\u57df*/\n"
"	border-top-left-radius: 10px;\n"
"	border-top-right-radius: 10px;\n"
"	border: none;\n"
"	background-color: #6A97C4;\n"
"}\n"
"#title_lab{\n"
"	color: white;\n"
"	font-size: 20px;\n"
"	font-weight: 700;\n"
"	padding-left: 5px;\n"
"}\n"
"#close_btn{\n"
"	border-image: url(:/title/ui/tools/resource/icon/title/close.png);\n"
"}\n"
"#close_btn:hover{\n"
"	margin: 1px;\n"
"}\n"
"#setting_scrollArea{\n"
"	padding: 5px;\n"
"}\n"
"#setting_scrollArea, #scrollAreaWidgetContents{\n"
"	/*border: 2px solid white;*/\n"
"	border: none;\n"
"	background: transparent;\n"
"}\n"
"#setting_scrollArea {\n"
"	border-bottom: 2px solid white;\n"
"}\n"
"\n"
"\n"
"/*\u767b\u5f55\u6807\u7b7e*/\n"
"QScrollArea QLabel{\n"
"	font-size: 15px;\n"
"	font-weight: 600;\n"
"	padding-left: 5px;\n"
"	padding-right: 5px;\n"
"}\n"
"QLi"
                        "neEdit, QPlainTextEdit{\n"
"	/*\u8f93\u5165\u6846*/\n"
"	background-color: white;\n"
"	font-size: 17px;\n"
"	padding-left: 5px;\n"
"	border-radius: 7px;\n"
"	color: #C94DAA;\n"
"}\n"
"QLineEdit:focus, QPlainTextEdit:focus{\n"
"	/*\u8f93\u5165\u6846\u805a\u7126*/\n"
"	background-color: #C2C6CC;\n"
"}\n"
"QRadioButton{\n"
"	font-size: 14px;\n"
"	font-weight: 700;\n"
"}\n"
"\n"
"QRadioButton::indicator {\n"
"	/*\u97f3\u8d28\u9009\u62e9\u5355\u5411\u6309\u94ae*/\n"
"	width: 13px;\n"
"	height: 13px;\n"
"	border: 1px solid white;\n"
"	border-radius: 5px;\n"
"}\n"
"QRadioButton::indicator:hover {\n"
"	/*\u97f3\u8d28\u9009\u62e9\u5355\u5411\u6309\u94ae \u60ac\u505c*/\n"
"	background-color: rgba(59, 143, 212, 0.3);\n"
"}\n"
"QRadioButton::indicator:checked {\n"
"	/*\u97f3\u8d28\u9009\u62e9\u5355\u5411\u6309\u94ae \u9009\u4e2d*/\n"
"	background-color: rgba(59, 143, 212, 0.5);\n"
"	border-image: url(:/settings/ui/tools/resource/icon/settings/check.png);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"#cookies_plainTextEdit{\n"
"	marg"
                        "in: 6px;\n"
"	padding: 4px;\n"
"}\n"
"\n"
"\n"
"[save]{\n"
"	/*\u4fdd\u5b58\u3001\u53d6\u6d88\u6309\u94ae*/\n"
"	font-size: 14px;\n"
"	border-radius: 5px;\n"
"	background-color: rgba(86, 151, 184, 0.3);\n"
"}\n"
"[save]:hover{\n"
"	/*\u4fdd\u5b58\u3001\u53d6\u6d88\u6309\u94ae\uff0c\u60ac\u505c*/\n"
"	color: white;\n"
"	background-color: rgba(86, 151, 184, 0.5);\n"
"}\n"
"[save]:pressed{\n"
"	/*\u4fdd\u5b58\u3001\u53d6\u6d88\u6309\u94ae\uff0c\u6309\u538b*/\n"
"	font-size: 14px;\n"
"	border-radius: 5px;\n"
"	background-color: rgba(86, 151, 184, 0.7);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"QScrollArea QPushButton:hover{\n"
"	margin: 1px;\n"
"}\n"
"/*\u6587\u4ef6\u5939\u9009\u62e9*/\n"
"#cache_path_btn, #save_path_btn{\n"
"	border-image: url(:/settings/ui/tools/resource/icon/settings/music_folder.png);\n"
"}\n"
"/*\u9009\u62e9\u6309\u94ae*/\n"
"#auto_play_btn, #clear_cache_btn, #db_animate_btn{\n"
"	border-radius: 8px;\n"
"	background-color: rgba(59, 143, 212, 0.5);\n"
"}\n"
"#auto_play_btn:checked, #clear_cache_btn:checke"
                        "d, #db_animate_btn:checked{\n"
"	border-image: url(:/settings/ui/tools/resource/icon/settings/check.png);\n"
"}\n"
"\n"
"/*\u94fe\u63a5\u6309\u94ae*/\n"
"#packmanager_link_btn, #logo_link_btn, #icon_link_btn, #icon_link_btn_2, #font_link_btn, #model_link_btn, #model_link_btn_2, #model_link_btn_3, #model_link_btn_4, #model_link_btn_5, #model_link_btn_6, #project_link_btn, #project_link_btn_2, #project_link_btn_3{\n"
"	border-image: url(:/settings/ui/tools/resource/icon/settings/link.png);\n"
"}\n"
"#github_link_btn {\n"
"	border-image: url(:/settings/ui/tools/resource/icon/settings/github.png);\n"
"}\n"
"\n"
"\n"
"/*\u5782\u76f4\u6eda\u52a8\u6761\u6837\u5f0f*/\n"
"QScrollBar::add-line, QScrollBar::sub-line {\n"
"    width: 0;  /* \u9690\u85cf\u6c34\u5e73\u6eda\u52a8\u6761\u7684\u7bad\u5934 */\n"
"    height: 0; /* \u9690\u85cf\u5782\u76f4\u6eda\u52a8\u6761\u7684\u7bad\u5934 */\n"
"}\n"
"QScrollBar::add-page, QScrollBar::sub-page {\n"
"    background: transparent;\n"
"    /*background: rgba(255, 255, 255, 0.5);*"
                        "/\n"
"	border: 0px;\n"
"	border-radius: 2px;\n"
"	padding-top: 2px;\n"
"	padding-bottom: 2px;\n"
"}\n"
"QScrollBar{\n"
"	width: 10px;\n"
"	border: 0px;\n"
"   	border-radius: 5px;\n"
"	padding: 2px;\n"
"}\n"
"QScrollBar::handle{\n"
"	width: 4px;\n"
"	border-radius: 2px;\n"
"	background-color: #83A7CC;\n"
"	background-color: rgba(131, 167, 204, 0.5);\n"
"}\n"
"QScrollBar::handle:hover{\n"
"	background-color: rgba(131, 167, 204, 0.8);\n"
"}\n"
"QScrollBar:vertical {\n"
"    border: none;          /* \u53bb\u9664\u6eda\u52a8\u6761\u6574\u4f53\u8fb9\u6846 */\n"
"    background: transparent;  /* \u80cc\u666f\u900f\u660e\uff08\u53ef\u9009\uff09 */\n"
"}\n"
"QScrollArea{\n"
"	padding-top: 5px;\n"
"	padding-bottom: 5px;\n"
"}\n"
"/*\u5782\u76f4\u6eda\u52a8\u6761\u6837\u5f0f*/")
        self.verticalLayout_2 = QVBoxLayout(self.settings_widget)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.move_widget = MoveWidget(self.settings_widget)
        self.move_widget.setObjectName(u"move_widget")
        self.move_widget.setMinimumSize(QSize(0, 45))
        self.horizontalLayout = QHBoxLayout(self.move_widget)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(7, 7, 15, 7)
        self.title_lab = QLabel(self.move_widget)
        self.title_lab.setObjectName(u"title_lab")
        self.title_lab.setMinimumSize(QSize(50, 35))
        self.title_lab.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout.addWidget(self.title_lab)

        self.horizontalSpacer = QSpacerItem(261, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)

        self.close_btn = QPushButton(self.move_widget)
        self.close_btn.setObjectName(u"close_btn")
        self.close_btn.setMinimumSize(QSize(19, 19))
        self.close_btn.setMaximumSize(QSize(19, 19))

        self.horizontalLayout.addWidget(self.close_btn)


        self.verticalLayout_2.addWidget(self.move_widget)

        self.setting_scrollArea = QScrollArea(self.settings_widget)
        self.setting_scrollArea.setObjectName(u"setting_scrollArea")
        self.setting_scrollArea.setWidgetResizable(True)
        self.scrollAreaWidgetContents = QWidget()
        self.scrollAreaWidgetContents.setObjectName(u"scrollAreaWidgetContents")
        self.scrollAreaWidgetContents.setGeometry(QRect(0, 0, 330, 1207))
        self.verticalLayout_3 = QVBoxLayout(self.scrollAreaWidgetContents)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(-1, -1, 5, -1)
        self.cache_path_lab = QLabel(self.scrollAreaWidgetContents)
        self.cache_path_lab.setObjectName(u"cache_path_lab")
        self.cache_path_lab.setMinimumSize(QSize(0, 35))
        self.cache_path_lab.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.cache_path_lab.setWordWrap(True)

        self.horizontalLayout_3.addWidget(self.cache_path_lab)

        self.cache_path_btn = QPushButton(self.scrollAreaWidgetContents)
        self.cache_path_btn.setObjectName(u"cache_path_btn")
        self.cache_path_btn.setMinimumSize(QSize(23, 23))
        self.cache_path_btn.setMaximumSize(QSize(23, 23))

        self.horizontalLayout_3.addWidget(self.cache_path_btn)

        self.horizontalSpacer_18 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_3.addItem(self.horizontalSpacer_18)


        self.verticalLayout_3.addLayout(self.horizontalLayout_3)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(-1, -1, 5, -1)
        self.save_path_lab = QLabel(self.scrollAreaWidgetContents)
        self.save_path_lab.setObjectName(u"save_path_lab")
        self.save_path_lab.setMinimumSize(QSize(0, 35))
        self.save_path_lab.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.save_path_lab.setWordWrap(True)

        self.horizontalLayout_4.addWidget(self.save_path_lab)

        self.save_path_btn = QPushButton(self.scrollAreaWidgetContents)
        self.save_path_btn.setObjectName(u"save_path_btn")
        self.save_path_btn.setMinimumSize(QSize(23, 23))
        self.save_path_btn.setMaximumSize(QSize(23, 23))

        self.horizontalLayout_4.addWidget(self.save_path_btn)

        self.horizontalSpacer_19 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_4.addItem(self.horizontalSpacer_19)


        self.verticalLayout_3.addLayout(self.horizontalLayout_4)

        self.horizontalLayout_19 = QHBoxLayout()
        self.horizontalLayout_19.setObjectName(u"horizontalLayout_19")
        self.horizontalLayout_19.setContentsMargins(-1, -1, 5, -1)
        self.auto_play_lab = QLabel(self.scrollAreaWidgetContents)
        self.auto_play_lab.setObjectName(u"auto_play_lab")
        self.auto_play_lab.setMinimumSize(QSize(0, 35))
        self.auto_play_lab.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.auto_play_lab.setWordWrap(True)

        self.horizontalLayout_19.addWidget(self.auto_play_lab)

        self.auto_play_btn = QPushButton(self.scrollAreaWidgetContents)
        self.auto_play_btn.setObjectName(u"auto_play_btn")
        self.auto_play_btn.setMinimumSize(QSize(25, 25))
        self.auto_play_btn.setMaximumSize(QSize(25, 25))
        self.auto_play_btn.setCheckable(True)

        self.horizontalLayout_19.addWidget(self.auto_play_btn)

        self.horizontalSpacer_20 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_19.addItem(self.horizontalSpacer_20)


        self.verticalLayout_3.addLayout(self.horizontalLayout_19)

        self.horizontalLayout_21 = QHBoxLayout()
        self.horizontalLayout_21.setObjectName(u"horizontalLayout_21")
        self.horizontalLayout_21.setContentsMargins(-1, -1, 5, -1)
        self.clear_cache_lab = QLabel(self.scrollAreaWidgetContents)
        self.clear_cache_lab.setObjectName(u"clear_cache_lab")
        self.clear_cache_lab.setMinimumSize(QSize(0, 35))
        self.clear_cache_lab.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.clear_cache_lab.setWordWrap(True)

        self.horizontalLayout_21.addWidget(self.clear_cache_lab)

        self.clear_cache_btn = QPushButton(self.scrollAreaWidgetContents)
        self.clear_cache_btn.setObjectName(u"clear_cache_btn")
        self.clear_cache_btn.setMinimumSize(QSize(25, 25))
        self.clear_cache_btn.setMaximumSize(QSize(25, 25))
        self.clear_cache_btn.setCheckable(True)

        self.horizontalLayout_21.addWidget(self.clear_cache_btn)

        self.horizontalSpacer_22 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_21.addItem(self.horizontalSpacer_22)


        self.verticalLayout_3.addLayout(self.horizontalLayout_21)

        self.horizontalLayout_22 = QHBoxLayout()
        self.horizontalLayout_22.setObjectName(u"horizontalLayout_22")
        self.horizontalLayout_22.setContentsMargins(-1, -1, 5, -1)
        self.db_animate_lab = QLabel(self.scrollAreaWidgetContents)
        self.db_animate_lab.setObjectName(u"db_animate_lab")
        self.db_animate_lab.setMinimumSize(QSize(0, 35))
        self.db_animate_lab.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.db_animate_lab.setWordWrap(True)

        self.horizontalLayout_22.addWidget(self.db_animate_lab)

        self.db_animate_btn = QPushButton(self.scrollAreaWidgetContents)
        self.db_animate_btn.setObjectName(u"db_animate_btn")
        self.db_animate_btn.setMinimumSize(QSize(25, 25))
        self.db_animate_btn.setMaximumSize(QSize(25, 25))
        self.db_animate_btn.setCheckable(True)

        self.horizontalLayout_22.addWidget(self.db_animate_btn)

        self.horizontalSpacer_23 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_22.addItem(self.horizontalSpacer_23)


        self.verticalLayout_3.addLayout(self.horizontalLayout_22)

        self.horizontalLayout_24 = QHBoxLayout()
        self.horizontalLayout_24.setObjectName(u"horizontalLayout_24")
        self.play_quality_lab = QLabel(self.scrollAreaWidgetContents)
        self.play_quality_lab.setObjectName(u"play_quality_lab")
        self.play_quality_lab.setMinimumSize(QSize(0, 35))
        self.play_quality_lab.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.play_quality_lab.setWordWrap(True)

        self.horizontalLayout_24.addWidget(self.play_quality_lab)

        self.play_standard_quality_radioButton = QRadioButton(self.scrollAreaWidgetContents)
        self.play_buttonGroup = QButtonGroup(settings)
        self.play_buttonGroup.setObjectName(u"play_buttonGroup")
        self.play_buttonGroup.addButton(self.play_standard_quality_radioButton)
        self.play_standard_quality_radioButton.setObjectName(u"play_standard_quality_radioButton")

        self.horizontalLayout_24.addWidget(self.play_standard_quality_radioButton)

        self.play_exhigh_quality_radioButton = QRadioButton(self.scrollAreaWidgetContents)
        self.play_buttonGroup.addButton(self.play_exhigh_quality_radioButton)
        self.play_exhigh_quality_radioButton.setObjectName(u"play_exhigh_quality_radioButton")

        self.horizontalLayout_24.addWidget(self.play_exhigh_quality_radioButton)

        self.play_lossless_quality_radioButton = QRadioButton(self.scrollAreaWidgetContents)
        self.play_buttonGroup.addButton(self.play_lossless_quality_radioButton)
        self.play_lossless_quality_radioButton.setObjectName(u"play_lossless_quality_radioButton")

        self.horizontalLayout_24.addWidget(self.play_lossless_quality_radioButton)

        self.horizontalSpacer_25 = QSpacerItem(30, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_24.addItem(self.horizontalSpacer_25)


        self.verticalLayout_3.addLayout(self.horizontalLayout_24)

        self.horizontalLayout_23 = QHBoxLayout()
        self.horizontalLayout_23.setObjectName(u"horizontalLayout_23")
        self.download_quality_lab = QLabel(self.scrollAreaWidgetContents)
        self.download_quality_lab.setObjectName(u"download_quality_lab")
        self.download_quality_lab.setMinimumSize(QSize(0, 35))
        self.download_quality_lab.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.download_quality_lab.setWordWrap(True)

        self.horizontalLayout_23.addWidget(self.download_quality_lab)

        self.download_standard_quality_radioButton = QRadioButton(self.scrollAreaWidgetContents)
        self.download_buttonGroup = QButtonGroup(settings)
        self.download_buttonGroup.setObjectName(u"download_buttonGroup")
        self.download_buttonGroup.addButton(self.download_standard_quality_radioButton)
        self.download_standard_quality_radioButton.setObjectName(u"download_standard_quality_radioButton")

        self.horizontalLayout_23.addWidget(self.download_standard_quality_radioButton)

        self.download_exhigh_quality_radioButton = QRadioButton(self.scrollAreaWidgetContents)
        self.download_buttonGroup.addButton(self.download_exhigh_quality_radioButton)
        self.download_exhigh_quality_radioButton.setObjectName(u"download_exhigh_quality_radioButton")

        self.horizontalLayout_23.addWidget(self.download_exhigh_quality_radioButton)

        self.download_lossless_quality_radioButton = QRadioButton(self.scrollAreaWidgetContents)
        self.download_buttonGroup.addButton(self.download_lossless_quality_radioButton)
        self.download_lossless_quality_radioButton.setObjectName(u"download_lossless_quality_radioButton")

        self.horizontalLayout_23.addWidget(self.download_lossless_quality_radioButton)

        self.horizontalSpacer_24 = QSpacerItem(30, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_23.addItem(self.horizontalSpacer_24)


        self.verticalLayout_3.addLayout(self.horizontalLayout_23)

        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.title_lab_4 = QLabel(self.scrollAreaWidgetContents)
        self.title_lab_4.setObjectName(u"title_lab_4")
        self.title_lab_4.setMinimumSize(QSize(0, 35))
        self.title_lab_4.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_5.addWidget(self.title_lab_4)

        self.horizontalSpacer_13 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_5.addItem(self.horizontalSpacer_13)


        self.verticalLayout_3.addLayout(self.horizontalLayout_5)

        self.cookies_plainTextEdit = QPlainTextEdit(self.scrollAreaWidgetContents)
        self.cookies_plainTextEdit.setObjectName(u"cookies_plainTextEdit")
        self.cookies_plainTextEdit.setMinimumSize(QSize(0, 200))

        self.verticalLayout_3.addWidget(self.cookies_plainTextEdit)

        self.horizontalLayout_10 = QHBoxLayout()
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.icon_title_lab_9 = QLabel(self.scrollAreaWidgetContents)
        self.icon_title_lab_9.setObjectName(u"icon_title_lab_9")
        self.icon_title_lab_9.setMinimumSize(QSize(0, 35))
        self.icon_title_lab_9.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_10.addWidget(self.icon_title_lab_9)

        self.packmanager_link_btn = IdButton(self.scrollAreaWidgetContents)
        self.packmanager_link_btn.setObjectName(u"packmanager_link_btn")
        self.packmanager_link_btn.setMinimumSize(QSize(20, 20))
        self.packmanager_link_btn.setMaximumSize(QSize(20, 20))

        self.horizontalLayout_10.addWidget(self.packmanager_link_btn)

        self.horizontalSpacer_6 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_10.addItem(self.horizontalSpacer_6)

        self.horizontalLayout_10.setStretch(2, 1)

        self.verticalLayout_3.addLayout(self.horizontalLayout_10)

        self.horizontalLayout_20 = QHBoxLayout()
        self.horizontalLayout_20.setObjectName(u"horizontalLayout_20")
        self.icon_title_lab_18 = QLabel(self.scrollAreaWidgetContents)
        self.icon_title_lab_18.setObjectName(u"icon_title_lab_18")
        self.icon_title_lab_18.setMinimumSize(QSize(0, 35))
        self.icon_title_lab_18.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_20.addWidget(self.icon_title_lab_18)

        self.logo_link_btn = IdButton(self.scrollAreaWidgetContents)
        self.logo_link_btn.setObjectName(u"logo_link_btn")
        self.logo_link_btn.setMinimumSize(QSize(20, 20))
        self.logo_link_btn.setMaximumSize(QSize(20, 20))

        self.horizontalLayout_20.addWidget(self.logo_link_btn)

        self.horizontalSpacer_21 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_20.addItem(self.horizontalSpacer_21)


        self.verticalLayout_3.addLayout(self.horizontalLayout_20)

        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.icon_title_lab_5 = QLabel(self.scrollAreaWidgetContents)
        self.icon_title_lab_5.setObjectName(u"icon_title_lab_5")
        self.icon_title_lab_5.setMinimumSize(QSize(0, 35))
        self.icon_title_lab_5.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_6.addWidget(self.icon_title_lab_5)

        self.icon_link_btn = IdButton(self.scrollAreaWidgetContents)
        self.icon_link_btn.setObjectName(u"icon_link_btn")
        self.icon_link_btn.setMinimumSize(QSize(20, 20))
        self.icon_link_btn.setMaximumSize(QSize(20, 20))

        self.horizontalLayout_6.addWidget(self.icon_link_btn)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_6.addItem(self.horizontalSpacer_2)


        self.verticalLayout_3.addLayout(self.horizontalLayout_6)

        self.horizontalLayout_25 = QHBoxLayout()
        self.horizontalLayout_25.setObjectName(u"horizontalLayout_25")
        self.icon_title_lab_19 = QLabel(self.scrollAreaWidgetContents)
        self.icon_title_lab_19.setObjectName(u"icon_title_lab_19")
        self.icon_title_lab_19.setMinimumSize(QSize(0, 35))
        self.icon_title_lab_19.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_25.addWidget(self.icon_title_lab_19)

        self.icon_link_btn_2 = IdButton(self.scrollAreaWidgetContents)
        self.icon_link_btn_2.setObjectName(u"icon_link_btn_2")
        self.icon_link_btn_2.setMinimumSize(QSize(20, 20))
        self.icon_link_btn_2.setMaximumSize(QSize(20, 20))

        self.horizontalLayout_25.addWidget(self.icon_link_btn_2)

        self.horizontalSpacer_26 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_25.addItem(self.horizontalSpacer_26)


        self.verticalLayout_3.addLayout(self.horizontalLayout_25)

        self.horizontalLayout_12 = QHBoxLayout()
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.icon_title_lab_11 = QLabel(self.scrollAreaWidgetContents)
        self.icon_title_lab_11.setObjectName(u"icon_title_lab_11")
        self.icon_title_lab_11.setMinimumSize(QSize(0, 35))
        self.icon_title_lab_11.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_12.addWidget(self.icon_title_lab_11)

        self.font_link_btn = IdButton(self.scrollAreaWidgetContents)
        self.font_link_btn.setObjectName(u"font_link_btn")
        self.font_link_btn.setMinimumSize(QSize(20, 20))
        self.font_link_btn.setMaximumSize(QSize(20, 20))

        self.horizontalLayout_12.addWidget(self.font_link_btn)

        self.horizontalSpacer_10 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_12.addItem(self.horizontalSpacer_10)


        self.verticalLayout_3.addLayout(self.horizontalLayout_12)

        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.icon_title_lab_6 = QLabel(self.scrollAreaWidgetContents)
        self.icon_title_lab_6.setObjectName(u"icon_title_lab_6")
        self.icon_title_lab_6.setMinimumSize(QSize(0, 35))
        self.icon_title_lab_6.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_7.addWidget(self.icon_title_lab_6)

        self.model_link_btn = IdButton(self.scrollAreaWidgetContents)
        self.model_link_btn.setObjectName(u"model_link_btn")
        self.model_link_btn.setMinimumSize(QSize(20, 20))
        self.model_link_btn.setMaximumSize(QSize(20, 20))

        self.horizontalLayout_7.addWidget(self.model_link_btn)

        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_7.addItem(self.horizontalSpacer_3)


        self.verticalLayout_3.addLayout(self.horizontalLayout_7)

        self.horizontalLayout_13 = QHBoxLayout()
        self.horizontalLayout_13.setObjectName(u"horizontalLayout_13")
        self.icon_title_lab_12 = QLabel(self.scrollAreaWidgetContents)
        self.icon_title_lab_12.setObjectName(u"icon_title_lab_12")
        self.icon_title_lab_12.setMinimumSize(QSize(0, 35))
        self.icon_title_lab_12.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_13.addWidget(self.icon_title_lab_12)

        self.model_link_btn_2 = IdButton(self.scrollAreaWidgetContents)
        self.model_link_btn_2.setObjectName(u"model_link_btn_2")
        self.model_link_btn_2.setMinimumSize(QSize(20, 20))
        self.model_link_btn_2.setMaximumSize(QSize(20, 20))

        self.horizontalLayout_13.addWidget(self.model_link_btn_2)

        self.horizontalSpacer_11 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_13.addItem(self.horizontalSpacer_11)


        self.verticalLayout_3.addLayout(self.horizontalLayout_13)

        self.horizontalLayout_14 = QHBoxLayout()
        self.horizontalLayout_14.setObjectName(u"horizontalLayout_14")
        self.icon_title_lab_13 = QLabel(self.scrollAreaWidgetContents)
        self.icon_title_lab_13.setObjectName(u"icon_title_lab_13")
        self.icon_title_lab_13.setMinimumSize(QSize(0, 35))
        self.icon_title_lab_13.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_14.addWidget(self.icon_title_lab_13)

        self.model_link_btn_3 = IdButton(self.scrollAreaWidgetContents)
        self.model_link_btn_3.setObjectName(u"model_link_btn_3")
        self.model_link_btn_3.setMinimumSize(QSize(20, 20))
        self.model_link_btn_3.setMaximumSize(QSize(20, 20))

        self.horizontalLayout_14.addWidget(self.model_link_btn_3)

        self.horizontalSpacer_12 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_14.addItem(self.horizontalSpacer_12)


        self.verticalLayout_3.addLayout(self.horizontalLayout_14)

        self.horizontalLayout_15 = QHBoxLayout()
        self.horizontalLayout_15.setObjectName(u"horizontalLayout_15")
        self.icon_title_lab_14 = QLabel(self.scrollAreaWidgetContents)
        self.icon_title_lab_14.setObjectName(u"icon_title_lab_14")
        self.icon_title_lab_14.setMinimumSize(QSize(0, 35))
        self.icon_title_lab_14.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_15.addWidget(self.icon_title_lab_14)

        self.model_link_btn_4 = IdButton(self.scrollAreaWidgetContents)
        self.model_link_btn_4.setObjectName(u"model_link_btn_4")
        self.model_link_btn_4.setMinimumSize(QSize(20, 20))
        self.model_link_btn_4.setMaximumSize(QSize(20, 20))

        self.horizontalLayout_15.addWidget(self.model_link_btn_4)

        self.horizontalSpacer_14 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_15.addItem(self.horizontalSpacer_14)


        self.verticalLayout_3.addLayout(self.horizontalLayout_15)

        self.horizontalLayout_16 = QHBoxLayout()
        self.horizontalLayout_16.setObjectName(u"horizontalLayout_16")
        self.icon_title_lab_15 = QLabel(self.scrollAreaWidgetContents)
        self.icon_title_lab_15.setObjectName(u"icon_title_lab_15")
        self.icon_title_lab_15.setMinimumSize(QSize(0, 35))
        self.icon_title_lab_15.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_16.addWidget(self.icon_title_lab_15)

        self.model_link_btn_5 = IdButton(self.scrollAreaWidgetContents)
        self.model_link_btn_5.setObjectName(u"model_link_btn_5")
        self.model_link_btn_5.setMinimumSize(QSize(20, 20))
        self.model_link_btn_5.setMaximumSize(QSize(20, 20))

        self.horizontalLayout_16.addWidget(self.model_link_btn_5)

        self.horizontalSpacer_15 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_16.addItem(self.horizontalSpacer_15)


        self.verticalLayout_3.addLayout(self.horizontalLayout_16)

        self.horizontalLayout_17 = QHBoxLayout()
        self.horizontalLayout_17.setObjectName(u"horizontalLayout_17")
        self.icon_title_lab_16 = QLabel(self.scrollAreaWidgetContents)
        self.icon_title_lab_16.setObjectName(u"icon_title_lab_16")
        self.icon_title_lab_16.setMinimumSize(QSize(0, 35))
        self.icon_title_lab_16.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_17.addWidget(self.icon_title_lab_16)

        self.model_link_btn_6 = IdButton(self.scrollAreaWidgetContents)
        self.model_link_btn_6.setObjectName(u"model_link_btn_6")
        self.model_link_btn_6.setMinimumSize(QSize(20, 20))
        self.model_link_btn_6.setMaximumSize(QSize(20, 20))

        self.horizontalLayout_17.addWidget(self.model_link_btn_6)

        self.horizontalSpacer_16 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_17.addItem(self.horizontalSpacer_16)


        self.verticalLayout_3.addLayout(self.horizontalLayout_17)

        self.horizontalLayout_8 = QHBoxLayout()
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.icon_title_lab_7 = QLabel(self.scrollAreaWidgetContents)
        self.icon_title_lab_7.setObjectName(u"icon_title_lab_7")
        self.icon_title_lab_7.setMinimumSize(QSize(0, 35))
        self.icon_title_lab_7.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_8.addWidget(self.icon_title_lab_7)

        self.project_link_btn = IdButton(self.scrollAreaWidgetContents)
        self.project_link_btn.setObjectName(u"project_link_btn")
        self.project_link_btn.setMinimumSize(QSize(20, 20))
        self.project_link_btn.setMaximumSize(QSize(20, 20))

        self.horizontalLayout_8.addWidget(self.project_link_btn)

        self.horizontalSpacer_4 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_8.addItem(self.horizontalSpacer_4)


        self.verticalLayout_3.addLayout(self.horizontalLayout_8)

        self.horizontalLayout_18 = QHBoxLayout()
        self.horizontalLayout_18.setObjectName(u"horizontalLayout_18")
        self.icon_title_lab_17 = QLabel(self.scrollAreaWidgetContents)
        self.icon_title_lab_17.setObjectName(u"icon_title_lab_17")
        self.icon_title_lab_17.setMinimumSize(QSize(0, 35))
        self.icon_title_lab_17.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_18.addWidget(self.icon_title_lab_17)

        self.project_link_btn_3 = IdButton(self.scrollAreaWidgetContents)
        self.project_link_btn_3.setObjectName(u"project_link_btn_3")
        self.project_link_btn_3.setMinimumSize(QSize(20, 20))
        self.project_link_btn_3.setMaximumSize(QSize(20, 20))

        self.horizontalLayout_18.addWidget(self.project_link_btn_3)

        self.horizontalSpacer_17 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_18.addItem(self.horizontalSpacer_17)


        self.verticalLayout_3.addLayout(self.horizontalLayout_18)

        self.horizontalLayout_11 = QHBoxLayout()
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
        self.icon_title_lab_10 = QLabel(self.scrollAreaWidgetContents)
        self.icon_title_lab_10.setObjectName(u"icon_title_lab_10")
        self.icon_title_lab_10.setMinimumSize(QSize(0, 35))
        self.icon_title_lab_10.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.icon_title_lab_10.setWordWrap(True)

        self.horizontalLayout_11.addWidget(self.icon_title_lab_10)

        self.project_link_btn_2 = IdButton(self.scrollAreaWidgetContents)
        self.project_link_btn_2.setObjectName(u"project_link_btn_2")
        self.project_link_btn_2.setMinimumSize(QSize(20, 20))
        self.project_link_btn_2.setMaximumSize(QSize(20, 20))

        self.horizontalLayout_11.addWidget(self.project_link_btn_2)

        self.horizontalSpacer_7 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_11.addItem(self.horizontalSpacer_7)

        self.horizontalLayout_11.setStretch(2, 1)

        self.verticalLayout_3.addLayout(self.horizontalLayout_11)

        self.horizontalLayout_9 = QHBoxLayout()
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.icon_title_lab_8 = QLabel(self.scrollAreaWidgetContents)
        self.icon_title_lab_8.setObjectName(u"icon_title_lab_8")
        self.icon_title_lab_8.setMinimumSize(QSize(0, 35))
        self.icon_title_lab_8.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_9.addWidget(self.icon_title_lab_8)

        self.github_link_btn = IdButton(self.scrollAreaWidgetContents)
        self.github_link_btn.setObjectName(u"github_link_btn")
        self.github_link_btn.setMinimumSize(QSize(20, 20))
        self.github_link_btn.setMaximumSize(QSize(20, 20))

        self.horizontalLayout_9.addWidget(self.github_link_btn)

        self.horizontalSpacer_5 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_9.addItem(self.horizontalSpacer_5)


        self.verticalLayout_3.addLayout(self.horizontalLayout_9)

        self.setting_scrollArea.setWidget(self.scrollAreaWidgetContents)

        self.verticalLayout_2.addWidget(self.setting_scrollArea)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setSpacing(26)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(-1, 15, -1, 15)
        self.horizontalSpacer_8 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer_8)

        self.save_btn = QPushButton(self.settings_widget)
        self.save_btn.setObjectName(u"save_btn")
        self.save_btn.setMinimumSize(QSize(85, 35))
        self.save_btn.setMaximumSize(QSize(85, 35))

        self.horizontalLayout_2.addWidget(self.save_btn)

        self.cancel_btn = QPushButton(self.settings_widget)
        self.cancel_btn.setObjectName(u"cancel_btn")
        self.cancel_btn.setMinimumSize(QSize(85, 35))
        self.cancel_btn.setMaximumSize(QSize(85, 35))

        self.horizontalLayout_2.addWidget(self.cancel_btn)

        self.horizontalSpacer_9 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer_9)


        self.verticalLayout_2.addLayout(self.horizontalLayout_2)


        self.verticalLayout.addWidget(self.settings_widget)


        self.retranslateUi(settings)
        self.close_btn.clicked.connect(settings.close)
        self.packmanager_link_btn.leftclick.connect(settings.open_browser)
        self.icon_link_btn.leftclick.connect(settings.open_browser)
        self.font_link_btn.leftclick.connect(settings.open_browser)
        self.model_link_btn.leftclick.connect(settings.open_browser)
        self.model_link_btn_2.leftclick.connect(settings.open_browser)
        self.model_link_btn_3.leftclick.connect(settings.open_browser)
        self.model_link_btn_4.leftclick.connect(settings.open_browser)
        self.model_link_btn_5.leftclick.connect(settings.open_browser)
        self.model_link_btn_6.leftclick.connect(settings.open_browser)
        self.project_link_btn.leftclick.connect(settings.open_browser)
        self.project_link_btn_3.leftclick.connect(settings.open_browser)
        self.project_link_btn_2.leftclick.connect(settings.open_browser)
        self.github_link_btn.leftclick.connect(settings.open_browser)
        self.cancel_btn.clicked.connect(settings.close)
        self.save_btn.clicked.connect(settings.save_settings)
        self.cache_path_btn.clicked.connect(settings.sellect_cache_path)
        self.save_path_btn.clicked.connect(settings.sellect_save_path)
        self.logo_link_btn.leftclick.connect(settings.open_browser)
        self.icon_link_btn_2.leftclick.connect(settings.open_browser)

        QMetaObject.connectSlotsByName(settings)
    # setupUi

    def retranslateUi(self, settings):
        settings.setWindowTitle(QCoreApplication.translate("settings", u"Form", None))
        self.title_lab.setText(QCoreApplication.translate("settings", u"\u8bbe\u7f6e", None))
        self.close_btn.setText("")
        self.cache_path_lab.setText(QCoreApplication.translate("settings", u"\u7f13\u5b58\u76ee\u5f55\uff1a", None))
        self.cache_path_lab.setProperty("title", QCoreApplication.translate("settings", u"-1", None))
        self.cache_path_btn.setText("")
        self.cache_path_btn.setProperty("music_folder", QCoreApplication.translate("settings", u"-1", None))
        self.save_path_lab.setText(QCoreApplication.translate("settings", u"\u4fdd\u5b58\u76ee\u5f55\uff1a", None))
        self.save_path_lab.setProperty("title", QCoreApplication.translate("settings", u"-1", None))
        self.save_path_btn.setText("")
        self.save_path_btn.setProperty("music_folder", QCoreApplication.translate("settings", u"-1", None))
        self.auto_play_lab.setText(QCoreApplication.translate("settings", u"\u81ea\u52a8\u8fde\u64ad", None))
        self.auto_play_lab.setProperty("title", QCoreApplication.translate("settings", u"-1", None))
        self.auto_play_btn.setText("")
        self.auto_play_btn.setProperty("select", QCoreApplication.translate("settings", u"-1", None))
        self.clear_cache_lab.setText(QCoreApplication.translate("settings", u"\u9000\u51fa\u6e05\u9664\u7f13\u5b58", None))
        self.clear_cache_lab.setProperty("title", QCoreApplication.translate("settings", u"-1", None))
        self.clear_cache_btn.setText("")
        self.clear_cache_btn.setProperty("select", QCoreApplication.translate("settings", u"-1", None))
        self.db_animate_lab.setText(QCoreApplication.translate("settings", u"\u5f00\u542f\u5f8b\u52a8", None))
        self.db_animate_lab.setProperty("title", QCoreApplication.translate("settings", u"-1", None))
        self.db_animate_btn.setText("")
        self.db_animate_btn.setProperty("select", QCoreApplication.translate("settings", u"-1", None))
        self.play_quality_lab.setText(QCoreApplication.translate("settings", u"\u64ad\u653e\u97f3\u8d28", None))
        self.play_quality_lab.setProperty("title", QCoreApplication.translate("settings", u"-1", None))
        self.play_standard_quality_radioButton.setText(QCoreApplication.translate("settings", u"\u6807\u51c6", None))
        self.play_standard_quality_radioButton.setProperty("quality", QCoreApplication.translate("settings", u"standard", None))
        self.play_standard_quality_radioButton.setProperty("type", QCoreApplication.translate("settings", u"acc", None))
        self.play_exhigh_quality_radioButton.setText(QCoreApplication.translate("settings", u"\u6781\u9ad8", None))
        self.play_exhigh_quality_radioButton.setProperty("quality", QCoreApplication.translate("settings", u"exhigh", None))
        self.play_exhigh_quality_radioButton.setProperty("type", QCoreApplication.translate("settings", u"acc", None))
        self.play_lossless_quality_radioButton.setText(QCoreApplication.translate("settings", u"\u65e0\u635f", None))
        self.play_lossless_quality_radioButton.setProperty("quality", QCoreApplication.translate("settings", u"lossless", None))
        self.play_lossless_quality_radioButton.setProperty("type", QCoreApplication.translate("settings", u"flac", None))
        self.download_quality_lab.setText(QCoreApplication.translate("settings", u"\u4e0b\u8f7d\u97f3\u8d28", None))
        self.download_quality_lab.setProperty("title", QCoreApplication.translate("settings", u"-1", None))
        self.download_standard_quality_radioButton.setText(QCoreApplication.translate("settings", u"\u6807\u51c6", None))
        self.download_standard_quality_radioButton.setProperty("quality", QCoreApplication.translate("settings", u"standard", None))
        self.download_standard_quality_radioButton.setProperty("type", QCoreApplication.translate("settings", u"acc", None))
        self.download_exhigh_quality_radioButton.setText(QCoreApplication.translate("settings", u"\u6781\u9ad8", None))
        self.download_exhigh_quality_radioButton.setProperty("quality", QCoreApplication.translate("settings", u"exhigh", None))
        self.download_exhigh_quality_radioButton.setProperty("type", QCoreApplication.translate("settings", u"acc", None))
        self.download_lossless_quality_radioButton.setText(QCoreApplication.translate("settings", u"\u65e0\u635f", None))
        self.download_lossless_quality_radioButton.setProperty("quality", QCoreApplication.translate("settings", u"lossless", None))
        self.download_lossless_quality_radioButton.setProperty("type", QCoreApplication.translate("settings", u"flac", None))
        self.title_lab_4.setText(QCoreApplication.translate("settings", u"cookies\uff1a", None))
        self.title_lab_4.setProperty("title", QCoreApplication.translate("settings", u"-1", None))
        self.cookies_plainTextEdit.setProperty("input", QCoreApplication.translate("settings", u"0", None))
        self.icon_title_lab_9.setText(QCoreApplication.translate("settings", u"py\u5305\u7ba1\u7406\u5de5\u5177\uff1aminiconda", None))
        self.icon_title_lab_9.setProperty("title", QCoreApplication.translate("settings", u"-1", None))
        self.packmanager_link_btn.setText("")
        self.packmanager_link_btn.setProperty("link", QCoreApplication.translate("settings", u"https://www.anaconda.com/docs/getting-started/miniconda/main", None))
        self.icon_title_lab_18.setText(QCoreApplication.translate("settings", u"logo\u5f15\u7528\uff1ashopify", None))
        self.icon_title_lab_18.setProperty("title", QCoreApplication.translate("settings", u"-1", None))
        self.logo_link_btn.setText("")
        self.logo_link_btn.setProperty("link", QCoreApplication.translate("settings", u"https://www.shopify.com/tools/logo-maker", None))
        self.icon_title_lab_5.setText(QCoreApplication.translate("settings", u"\u56fe\u6807\u5f15\u7528\uff1astreamline", None))
        self.icon_title_lab_5.setProperty("title", QCoreApplication.translate("settings", u"-1", None))
        self.icon_link_btn.setText("")
        self.icon_link_btn.setProperty("link", QCoreApplication.translate("settings", u"https://www.streamlinehq.com/", None))
        self.icon_title_lab_19.setText(QCoreApplication.translate("settings", u"\u56fe\u6807\u5f15\u75282\uff1a\u7b80\u5355\u8bbe\u8ba1", None))
        self.icon_title_lab_19.setProperty("title", QCoreApplication.translate("settings", u"-1", None))
        self.icon_link_btn_2.setText("")
        self.icon_link_btn_2.setProperty("link", QCoreApplication.translate("settings", u"https://jiandan.link/app/logo-design", None))
        self.icon_title_lab_11.setText(QCoreApplication.translate("settings", u"\u5b57\u4f53\u5f15\u7528\uff1a\u7ad9\u9177\u5feb\u4e50\u4f53", None))
        self.icon_title_lab_11.setProperty("title", QCoreApplication.translate("settings", u"-1", None))
        self.font_link_btn.setText("")
        self.font_link_btn.setProperty("link", QCoreApplication.translate("settings", u"https://www.zcool.com.cn/assets/ZNTY0MA==", None))
        self.icon_title_lab_6.setText(QCoreApplication.translate("settings", u"\u7b2c\u4e09\u65b9\u6a21\u5757\uff1afake-useragent", None))
        self.icon_title_lab_6.setProperty("title", QCoreApplication.translate("settings", u"-1", None))
        self.model_link_btn.setText("")
        self.model_link_btn.setProperty("link", QCoreApplication.translate("settings", u"https://pypi.org/project/fake-useragent/", None))
        self.icon_title_lab_12.setText(QCoreApplication.translate("settings", u"\u7b2c\u4e09\u65b9\u6a21\u5757\uff1ahttpx", None))
        self.icon_title_lab_12.setProperty("title", QCoreApplication.translate("settings", u"-1", None))
        self.model_link_btn_2.setText("")
        self.model_link_btn_2.setProperty("link", QCoreApplication.translate("settings", u"https://www.python-httpx.org/", None))
        self.icon_title_lab_13.setText(QCoreApplication.translate("settings", u"\u7b2c\u4e09\u65b9\u6a21\u5757\uff1apyside6", None))
        self.icon_title_lab_13.setProperty("title", QCoreApplication.translate("settings", u"-1", None))
        self.model_link_btn_3.setText("")
        self.model_link_btn_3.setProperty("link", QCoreApplication.translate("settings", u"https://doc.qt.io/qtforpython-6/", None))
        self.icon_title_lab_14.setText(QCoreApplication.translate("settings", u"\u7b2c\u4e09\u65b9\u6a21\u5757\uff1anmupy", None))
        self.icon_title_lab_14.setProperty("title", QCoreApplication.translate("settings", u"-1", None))
        self.model_link_btn_4.setText("")
        self.model_link_btn_4.setProperty("link", QCoreApplication.translate("settings", u"https://numpy.org/", None))
        self.icon_title_lab_15.setText(QCoreApplication.translate("settings", u"\u7b2c\u4e09\u65b9\u6a21\u5757\uff1alibrosa", None))
        self.icon_title_lab_15.setProperty("title", QCoreApplication.translate("settings", u"-1", None))
        self.model_link_btn_5.setText("")
        self.model_link_btn_5.setProperty("link", QCoreApplication.translate("settings", u"https://librosa.org/", None))
        self.icon_title_lab_16.setText(QCoreApplication.translate("settings", u"\u7b2c\u4e09\u65b9\u6a21\u5757\uff1apydub", None))
        self.icon_title_lab_16.setProperty("title", QCoreApplication.translate("settings", u"-1", None))
        self.model_link_btn_6.setText("")
        self.model_link_btn_6.setProperty("link", QCoreApplication.translate("settings", u"https://pypi.org/project/pydub/", None))
        self.icon_title_lab_7.setText(QCoreApplication.translate("settings", u"\u53c2\u8003\u9879\u76ee\uff1amusicbox", None))
        self.icon_title_lab_7.setProperty("title", QCoreApplication.translate("settings", u"-1", None))
        self.project_link_btn.setText("")
        self.project_link_btn.setProperty("link", QCoreApplication.translate("settings", u"https://github.com/darknessomi/musicbox", None))
        self.icon_title_lab_17.setText(QCoreApplication.translate("settings", u"\u53c2\u8003\u9879\u76ee\uff1anetmusic-node", None))
        self.icon_title_lab_17.setProperty("title", QCoreApplication.translate("settings", u"-1", None))
        self.project_link_btn_3.setText("")
        self.project_link_btn_3.setProperty("link", QCoreApplication.translate("settings", u"https://github.com/sqaiyan/netmusic-node", None))
        self.icon_title_lab_10.setText(QCoreApplication.translate("settings", u"\u53c2\u8003\u9879\u76ee\uff1apyncm", None))
        self.icon_title_lab_10.setProperty("title", QCoreApplication.translate("settings", u"-1", None))
        self.project_link_btn_2.setText("")
        self.project_link_btn_2.setProperty("link", QCoreApplication.translate("settings", u"https://github.com/mos9527/pyncm", None))
        self.icon_title_lab_8.setText(QCoreApplication.translate("settings", u"\u9879\u76ee\u5730\u5740\uff1aGithub", None))
        self.icon_title_lab_8.setProperty("title", QCoreApplication.translate("settings", u"-1", None))
        self.github_link_btn.setText("")
        self.github_link_btn.setProperty("link", QCoreApplication.translate("settings", u"0", None))
        self.save_btn.setText(QCoreApplication.translate("settings", u"\u4fdd\u5b58", None))
        self.save_btn.setProperty("save", QCoreApplication.translate("settings", u"0", None))
        self.cancel_btn.setText(QCoreApplication.translate("settings", u"\u53d6\u6d88", None))
        self.cancel_btn.setProperty("save", QCoreApplication.translate("settings", u"0", None))
    # retranslateUi

