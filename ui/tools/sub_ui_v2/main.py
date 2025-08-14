# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main.ui'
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
from PySide6.QtWidgets import (QApplication, QButtonGroup, QGridLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QScrollArea,
    QSizePolicy, QSlider, QSpacerItem, QStackedWidget,
    QVBoxLayout, QWidget)

from ui.tools.base.animatebar import AnimatedBar
from ui.tools.base.movewidget import MoveWidget
from ui.tools.base.musictimeslider import MusicTimeSlider
import resource_rc

class Ui_main(object):
    def setupUi(self, main):
        if not main.objectName():
            main.setObjectName(u"main")
        main.resize(1100, 850)
        main.setMinimumSize(QSize(1100, 850))
        main.setMaximumSize(QSize(16777215, 16777215))
        main.setStyleSheet(u"")
        self.verticalLayout = QVBoxLayout(main)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.main_widget = QWidget(main)
        self.main_widget.setObjectName(u"main_widget")
        self.main_widget.setStyleSheet(u"*{\n"
"	/*border: 2px solid white;*/\n"
"	font-family: ZCOOL KuaiLe;\n"
"	color: #2C8FE6;\n"
"}\n"
"#main_widget{\n"
"	background: #BCCFE8;\n"
"	border-radius: 15px;\n"
"}\n"
"#move_widget{\n"
"	/*\u62d6\u62fd\u533a\u57df*/\n"
"	border-top-left-radius: 10px;\n"
"	border-top-right-radius: 10px;\n"
"	border: none;\n"
"	background-color: #6A97C4;\n"
"}\n"
"\n"
"QPushButton[title]:hover{\n"
"	/*\u72b6\u6001\u680f\u6309\u94ae\u60ac\u505c*/\n"
"	margin: 2px;\n"
"}\n"
"#user_name_lab{\n"
"	/*\u7528\u6237\u540d\u79f0\u6807\u7b7e*/\n"
"	color: white;\n"
"	font-size: 18px;\n"
"	font-weight: 900px;\n"
"}\n"
"/*\u9875\u9762\u5207\u6362\u6309\u94ae*/\n"
"QPushButton[page]{\n"
"	background: rgba(255, 255, 255, 0.5);\n"
"	border-radius: 7px;\n"
"	font-size: 17px;\n"
"	font-weight: 700px;\n"
"}\n"
"QPushButton[page]:hover{\n"
"	border: none;\n"
"	background: rgba(44, 143, 230, 0.4);\n"
"}\n"
"QPushButton[page]:checked{\n"
"	border: none;\n"
"	background: #2C8FE6;\n"
"	color: white;\n"
"}\n"
"/*\u9875\u9762\u5207\u6362\u6309\u94ae"
                        "*/\n"
"/*\u5185\u5bb9\u533a\u57df*/\n"
"#content_stackedWidget QWidget{\n"
"	background: transparent;\n"
"}\n"
"#content_stackedWidget QScrollArea{\n"
"	border: none;\n"
"}\n"
"/*\u98ce\u683c\u6309\u94ae\u6837\u5f0f*/\n"
"QPushButton#style_all_btn, QPushButton#style_popular_btn, QPushButton#style_ballad_btn, QPushButton#style_light_btn, QPushButton#style_learn_btn, QPushButton#style_sport_btn, QPushButton#style_driving_btn{\n"
"	font-size: 16px;\n"
"	font-weight: 700;\n"
"	background: rgba(255, 255, 255, 0.5);\n"
"	border-radius: 8px;\n"
"}\n"
"QPushButton#style_all_btn:hover, QPushButton#style_popular_btn:hover, QPushButton#style_ballad_btn:hover, QPushButton#style_light_btn:hover, QPushButton#style_learn_btn:hover, QPushButton#style_sport_btn:hover, QPushButton#style_driving_btn:hover{\n"
"	border: none;\n"
"	background: rgba(44, 143, 230, 0.4);\n"
"}\n"
"QPushButton#style_all_btn:checked, QPushButton#style_popular_btn:checked, QPushButton#style_ballad_btn:checked, QPushButton#style_light_btn:checked, QPushB"
                        "utton#style_learn_btn:checked, QPushButton#style_sport_btn:checked, QPushButton#style_driving_btn:checked{\n"
"	border: none;\n"
"	background: #2C8FE6;\n"
"	color: white;\n"
"}\n"
"/*\u4e91\u76d8*/\n"
"/*\u9875\u9762\u5b50\u6807\u9898\u6837\u5f0f*/\n"
"#title_lab_1, #title_lab_2, #playlist_lab, #music_name_display_lab{\n"
"	font-size: 35px;\n"
"	font-weight: 900px;\n"
"}\n"
"/*\u641c\u7d22\u9875*/\n"
"#search_lab{\n"
"	font-size: 25px;\n"
"	font-weight: 900px;\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"/*\u6b4c\u5355\u9875*/\n"
"#playlist_lab{\n"
"	padding-left: 15px;\n"
"	font-size: 28px;\n"
"	font-weight: 900px;\n"
"}\n"
"#playlist_img_btn{\n"
"	border-radius: 10px;\n"
"}\n"
"\n"
"\n"
"/*\u4e91\u76d8*/\n"
"/*\u641c\u7d22\u6846*/\n"
"QLineEdit#search_lineEdit{\n"
"	border: none;\n"
"	border-radius: 7px;\n"
"	padding-left: 5px;\n"
"	font-size: 18px;\n"
"	font-weight: 900px;\n"
"	background-color: #FFFFFF;\n"
"}\n"
"QLineEdit#search_lineEdit:focus{\n"
"	background: #A3BDD9;\n"
"}\n"
"/*\u641c\u7d22\u6846*/\n"
"/*\u5782"
                        "\u76f4\u6eda\u52a8\u6761\u6837\u5f0f*/\n"
"QScrollBar::add-line, QScrollBar::sub-line {\n"
"    width: 0;  /* \u9690\u85cf\u6c34\u5e73\u6eda\u52a8\u6761\u7684\u7bad\u5934 */\n"
"    height: 0; /* \u9690\u85cf\u5782\u76f4\u6eda\u52a8\u6761\u7684\u7bad\u5934 */\n"
"}\n"
"QScrollBar::add-page, QScrollBar::sub-page {\n"
"    background: transparent;\n"
"    /*background: rgba(255, 255, 255, 0.5);*/\n"
"	border: 0px;\n"
"	border-radius: 2px;\n"
"	padding-top: 2px;\n"
"    padding-bottom: 2px;\n"
"}\n"
"QScrollBar{\n"
"    width: 10px;\n"
"    border: 0px;\n"
"    border-radius: 5px;\n"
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
"    background: transparent;  /* \u80cc\u666f\u900f\u660e"
                        "\uff08\u53ef\u9009\uff09 */\n"
"}\n"
"QScrollArea .QWidget{\n"
"	border: none;\n"
"}\n"
"QScrollArea{\n"
"	padding-top: 5px;\n"
"	padding-bottom: 5px;\n"
"}\n"
"/*\u5782\u76f4\u6eda\u52a8\u6761\u6837\u5f0f*/\n"
"\n"
"\n"
"\n"
"\n"
"/*\u5206\u8d1d\u8fdb\u5ea6\u6761\u6837\u5f0f*/\n"
"QProgressBar{\n"
"	border: none;\n"
"	background: transparent;\n"
"}\n"
"QProgressBar::chunk {\n"
"	border-radius: 3px;\n"
"	background-color: qlineargradient(\n"
"		x1:0, y1:0,\n"
"		x2:0, y2:1,\n"
"		/*stop:0 rgba(104, 151, 204, 0.2),\n"
"		stop:1 rgba(104, 151, 204, 0.6)*/\n"
"		stop:0 rgba(104, 151, 204, 0.3),\n"
"		stop:1 rgba(104, 151, 204, 0.7)\n"
"	);\n"
"\n"
"}\n"
"/*\u5206\u8d1d\u8fdb\u5ea6\u6761\u6837\u5f0f*/\n"
"\n"
"/*\u64ad\u653e\u533a\u57df*/\n"
"#music_img_btn{\n"
"	border-radius: 15px;\n"
"}\n"
"#music_name_lab{\n"
"	font-size: 20px;\n"
"	font-weight: 800px;\n"
"}\n"
"#music_name_lab:hover{\n"
"	color: #E06783;\n"
"}\n"
"#artist_lab{\n"
"	color: #67A8E0;\n"
"	font-size: 17px;\n"
"	font-weight: 600px;\n"
"}\n"
"\n"
""
                        "\n"
"/*\u8fdb\u5ea6\u6ed1\u52a8\u6761*/\n"
"QSlider#music_time_slider{\n"
"	margin: 3px;\n"
"}\n"
"QSlider#music_time_slider::groove \n"
"{\n"
"	padding-left: -2px;\n"
"	padding-right: -2px; \n"
"	background:white;\n"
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
"\n"
"/*\u97f3\u91cf\u6ed1\u52a8\u6761*/\n"
"QSlider#volume_slider::groove \n"
"{\n"
"	background:white;\n"
"	height:4px;\n"
"	border-radius: 2px;\n"
"}\n"
"\n"
"QSlider#volume_slider::sub-page \n"
"{\n"
""
                        "	background-color: #63A5DB;\n"
"	border-radius: 2px;\n"
"}\n"
"\n"
"QSlider#volume_slider::add-page \n"
"{\n"
"	background-color: #8DBAE0;\n"
"	border-radius: 2px;\n"
"}\n"
"\n"
"QSlider#volume_slider::handle    \n"
"{\n"
"	height: 8px;  \n"
"	width: 8px;\n"
"	border-radius: 4px;\n"
"	background: #2C8FE6;\n"
"	margin-top: -2px;\n"
"	margin-bottom: -2px;\n"
"}\n"
"QSlider#volume_slider::handle:hover\n"
"{\n"
"	background: white;\n"
"}\n"
"/*\u97f3\u91cf\u6ed1\u52a8\u6761*/\n"
"/*\u65f6\u95f4\u6807\u7b7e*/\n"
"[duration]{\n"
"	font-size: 16px;\n"
"	font-weight: 700;\n"
"}\n"
"\n"
"\n"
"/*\u64ad\u653e\u533a\u57df*/\n"
"#play_widget{\n"
"	border-bottom-left-radius: 10px;\n"
"	border-bottom-right-radius: 10px;\n"
"}\n"
"\n"
"/*\u56fe\u6807\u8bbe\u7f6e*/\n"
"#close_btn{\n"
"	border-image: url(:/title/ui/tools/resource/icon/title/close.png);\n"
"}\n"
"#min_btn{\n"
"	border-image: url(:/title/ui/tools/resource/icon/title/min.png);\n"
"}\n"
"#settings_btn{\n"
"	border-image: url(:/title/ui/tools/resource/icon/title/set"
                        "tings.png);\n"
"}\n"
"#net_btn{\n"
"	border-image:  url(:/title/ui/tools/resource/icon/title/wifi.png);\n"
"}\n"
"\n"
"#user_img_btn{\n"
"	border-image: url(:/title/ui/tools/resource/icon/title/user.png);\n"
"}\n"
"#sub_search_btn{\n"
"	border-image: url(:/music/ui/tools/resource/icon/music/search_2.png);\n"
"	border-width: 2px; /* \u63a7\u5236\u8fb9\u6846\u56fe\u7247\u7684\u5bbd\u5ea6 */\n"
"}\n"
"#sub_search_btn:hover {\n"
"	margin: 1px;\n"
"	background: rgba(255, 255, 255, 0.2);\n"
"}\n"
"#sub_search_btn:pressed {\n"
"	margin: 2px;\n"
"}\n"
"\n"
"#download_btn{\n"
"	border-image: url(:/play/ui/tools/resource/icon/play/download.png);\n"
"}\n"
"#prev_btn{\n"
"	border-image: url(:/play/ui/tools/resource/icon/play/previous.png);\n"
"}\n"
"#play_btn{\n"
"	border-image: url(:/play/ui/tools/resource/icon/play/play.png);\n"
"}\n"
"#next_btn{\n"
"	border-image: url(:/play/ui/tools/resource/icon/play/next.png);\n"
"}\n"
"#repeat_btn{\n"
"	border-image: url(:/play/ui/tools/resource/icon/play/repeat_order.png);\n"
"}\n"
""
                        "\n"
"QPushButton[play]:hover{\n"
"	/*\u64ad\u653e\u7c7b\u6309\u94ae\u60ac\u505c*/\n"
"	margin: 2px;\n"
"}\n"
"QPushButton[play]:pressed{\n"
"	/*\u64ad\u653e\u7c7b\u6309\u94ae\u6309\u538b*/\n"
"	margin: 3px;\n"
"}\n"
"\n"
"\n"
"#volume_btn{\n"
"	border-image: url(:/play/ui/tools/resource/icon/play/volume2.png);\n"
"}\n"
"\n"
"\n"
"#mini_btn{\n"
"	border-image: url(:/play/ui/tools/resource/icon/play/minipage.png);\n"
"}\n"
"#mini_btn:hover{\n"
"	margin: 1px;\n"
"}\n"
"#mini_btn:pressed{\n"
"	margin: 2px;\n"
"}\n"
"\n"
"\n"
"")
        self.verticalLayout_7 = QVBoxLayout(self.main_widget)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.verticalLayout_7.setContentsMargins(0, 0, 0, 0)
        self.move_widget = MoveWidget(self.main_widget)
        self.move_widget.setObjectName(u"move_widget")
        self.move_widget.setMinimumSize(QSize(500, 46))
        self.move_widget.setMaximumSize(QSize(16777215, 46))
        self.horizontalLayout = QHBoxLayout(self.move_widget)
        self.horizontalLayout.setSpacing(25)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(15, -1, 25, -1)
        self.user_img_btn = QPushButton(self.move_widget)
        self.user_img_btn.setObjectName(u"user_img_btn")
        self.user_img_btn.setMinimumSize(QSize(25, 25))
        self.user_img_btn.setMaximumSize(QSize(25, 25))

        self.horizontalLayout.addWidget(self.user_img_btn)

        self.user_name_lab = QLabel(self.move_widget)
        self.user_name_lab.setObjectName(u"user_name_lab")
        self.user_name_lab.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout.addWidget(self.user_name_lab)

        self.horizontalSpacer = QSpacerItem(664, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)

        self.net_btn = QPushButton(self.move_widget)
        self.net_btn.setObjectName(u"net_btn")
        self.net_btn.setMinimumSize(QSize(15, 15))
        self.net_btn.setMaximumSize(QSize(15, 15))

        self.horizontalLayout.addWidget(self.net_btn)

        self.settings_btn = QPushButton(self.move_widget)
        self.settings_btn.setObjectName(u"settings_btn")
        self.settings_btn.setMinimumSize(QSize(15, 15))
        self.settings_btn.setMaximumSize(QSize(15, 15))

        self.horizontalLayout.addWidget(self.settings_btn)

        self.min_btn = QPushButton(self.move_widget)
        self.min_btn.setObjectName(u"min_btn")
        self.min_btn.setMinimumSize(QSize(15, 15))
        self.min_btn.setMaximumSize(QSize(15, 15))

        self.horizontalLayout.addWidget(self.min_btn)

        self.close_btn = QPushButton(self.move_widget)
        self.close_btn.setObjectName(u"close_btn")
        self.close_btn.setMinimumSize(QSize(15, 15))
        self.close_btn.setMaximumSize(QSize(15, 15))

        self.horizontalLayout.addWidget(self.close_btn)


        self.verticalLayout_7.addWidget(self.move_widget)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setSpacing(80)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(-1, 10, -1, 10)
        self.horizontalSpacer_4 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_3.addItem(self.horizontalSpacer_4)

        self.recommend_playlist_btn = QPushButton(self.main_widget)
        self.page_buttonGroup = QButtonGroup(main)
        self.page_buttonGroup.setObjectName(u"page_buttonGroup")
        self.page_buttonGroup.addButton(self.recommend_playlist_btn)
        self.recommend_playlist_btn.setObjectName(u"recommend_playlist_btn")
        self.recommend_playlist_btn.setMinimumSize(QSize(100, 32))
        self.recommend_playlist_btn.setMaximumSize(QSize(100, 32))
        self.recommend_playlist_btn.setCheckable(True)

        self.horizontalLayout_3.addWidget(self.recommend_playlist_btn)

        self.recommend_music_btn = QPushButton(self.main_widget)
        self.page_buttonGroup.addButton(self.recommend_music_btn)
        self.recommend_music_btn.setObjectName(u"recommend_music_btn")
        self.recommend_music_btn.setMinimumSize(QSize(100, 32))
        self.recommend_music_btn.setMaximumSize(QSize(100, 32))
        self.recommend_music_btn.setCheckable(True)

        self.horizontalLayout_3.addWidget(self.recommend_music_btn)

        self.search_btn = QPushButton(self.main_widget)
        self.page_buttonGroup.addButton(self.search_btn)
        self.search_btn.setObjectName(u"search_btn")
        self.search_btn.setMinimumSize(QSize(100, 32))
        self.search_btn.setMaximumSize(QSize(100, 32))
        self.search_btn.setCheckable(True)

        self.horizontalLayout_3.addWidget(self.search_btn)

        self.playlist_music_btn = QPushButton(self.main_widget)
        self.page_buttonGroup.addButton(self.playlist_music_btn)
        self.playlist_music_btn.setObjectName(u"playlist_music_btn")
        self.playlist_music_btn.setMinimumSize(QSize(100, 32))
        self.playlist_music_btn.setMaximumSize(QSize(100, 32))
        self.playlist_music_btn.setCheckable(True)

        self.horizontalLayout_3.addWidget(self.playlist_music_btn)

        self.playpage_btn = QPushButton(self.main_widget)
        self.page_buttonGroup.addButton(self.playpage_btn)
        self.playpage_btn.setObjectName(u"playpage_btn")
        self.playpage_btn.setMinimumSize(QSize(100, 32))
        self.playpage_btn.setMaximumSize(QSize(100, 32))
        self.playpage_btn.setCheckable(True)

        self.horizontalLayout_3.addWidget(self.playpage_btn)

        self.horizontalSpacer_5 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_3.addItem(self.horizontalSpacer_5)


        self.verticalLayout_7.addLayout(self.horizontalLayout_3)

        self.content_stackedWidget = QStackedWidget(self.main_widget)
        self.content_stackedWidget.setObjectName(u"content_stackedWidget")
        self.content_stackedWidget.setStyleSheet(u"")
        self.recommend_playlist_page = QWidget()
        self.recommend_playlist_page.setObjectName(u"recommend_playlist_page")
        self.verticalLayout_3 = QVBoxLayout(self.recommend_playlist_page)
        self.verticalLayout_3.setSpacing(10)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setSpacing(10)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalSpacer_6 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_4.addItem(self.horizontalSpacer_6)

        self.title_lab_1 = QLabel(self.recommend_playlist_page)
        self.title_lab_1.setObjectName(u"title_lab_1")
        self.title_lab_1.setMinimumSize(QSize(200, 45))
        self.title_lab_1.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.title_lab_1.setWordWrap(False)

        self.horizontalLayout_4.addWidget(self.title_lab_1)

        self.horizontalSpacer_7 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_4.addItem(self.horizontalSpacer_7)


        self.verticalLayout_3.addLayout(self.horizontalLayout_4)

        self.horizontalLayout_13 = QHBoxLayout()
        self.horizontalLayout_13.setSpacing(30)
        self.horizontalLayout_13.setObjectName(u"horizontalLayout_13")
        self.horizontalSpacer_18 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_13.addItem(self.horizontalSpacer_18)

        self.style_all_btn = QPushButton(self.recommend_playlist_page)
        self.playlist_style_buttonGroup = QButtonGroup(main)
        self.playlist_style_buttonGroup.setObjectName(u"playlist_style_buttonGroup")
        self.playlist_style_buttonGroup.addButton(self.style_all_btn)
        self.style_all_btn.setObjectName(u"style_all_btn")
        self.style_all_btn.setMinimumSize(QSize(60, 35))
        self.style_all_btn.setMaximumSize(QSize(60, 35))
        self.style_all_btn.setCheckable(True)

        self.horizontalLayout_13.addWidget(self.style_all_btn)

        self.style_popular_btn = QPushButton(self.recommend_playlist_page)
        self.playlist_style_buttonGroup.addButton(self.style_popular_btn)
        self.style_popular_btn.setObjectName(u"style_popular_btn")
        self.style_popular_btn.setMinimumSize(QSize(60, 35))
        self.style_popular_btn.setMaximumSize(QSize(60, 35))
        self.style_popular_btn.setCheckable(True)

        self.horizontalLayout_13.addWidget(self.style_popular_btn)

        self.style_ballad_btn = QPushButton(self.recommend_playlist_page)
        self.playlist_style_buttonGroup.addButton(self.style_ballad_btn)
        self.style_ballad_btn.setObjectName(u"style_ballad_btn")
        self.style_ballad_btn.setMinimumSize(QSize(60, 35))
        self.style_ballad_btn.setMaximumSize(QSize(60, 35))
        self.style_ballad_btn.setCheckable(True)

        self.horizontalLayout_13.addWidget(self.style_ballad_btn)

        self.style_light_btn = QPushButton(self.recommend_playlist_page)
        self.playlist_style_buttonGroup.addButton(self.style_light_btn)
        self.style_light_btn.setObjectName(u"style_light_btn")
        self.style_light_btn.setMinimumSize(QSize(60, 35))
        self.style_light_btn.setMaximumSize(QSize(60, 35))
        self.style_light_btn.setCheckable(True)

        self.horizontalLayout_13.addWidget(self.style_light_btn)

        self.style_learn_btn = QPushButton(self.recommend_playlist_page)
        self.playlist_style_buttonGroup.addButton(self.style_learn_btn)
        self.style_learn_btn.setObjectName(u"style_learn_btn")
        self.style_learn_btn.setMinimumSize(QSize(60, 35))
        self.style_learn_btn.setMaximumSize(QSize(60, 35))
        self.style_learn_btn.setCheckable(True)

        self.horizontalLayout_13.addWidget(self.style_learn_btn)

        self.style_sport_btn = QPushButton(self.recommend_playlist_page)
        self.playlist_style_buttonGroup.addButton(self.style_sport_btn)
        self.style_sport_btn.setObjectName(u"style_sport_btn")
        self.style_sport_btn.setMinimumSize(QSize(60, 35))
        self.style_sport_btn.setMaximumSize(QSize(60, 35))
        self.style_sport_btn.setCheckable(True)

        self.horizontalLayout_13.addWidget(self.style_sport_btn)

        self.style_driving_btn = QPushButton(self.recommend_playlist_page)
        self.playlist_style_buttonGroup.addButton(self.style_driving_btn)
        self.style_driving_btn.setObjectName(u"style_driving_btn")
        self.style_driving_btn.setMinimumSize(QSize(60, 35))
        self.style_driving_btn.setMaximumSize(QSize(60, 35))
        self.style_driving_btn.setCheckable(True)

        self.horizontalLayout_13.addWidget(self.style_driving_btn)

        self.horizontalSpacer_19 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_13.addItem(self.horizontalSpacer_19)


        self.verticalLayout_3.addLayout(self.horizontalLayout_13)

        self.recommend_playlist_scrollArea = QScrollArea(self.recommend_playlist_page)
        self.recommend_playlist_scrollArea.setObjectName(u"recommend_playlist_scrollArea")
        self.recommend_playlist_scrollArea.setWidgetResizable(True)
        self.scrollAreaWidgetContents = QWidget()
        self.scrollAreaWidgetContents.setObjectName(u"scrollAreaWidgetContents")
        self.scrollAreaWidgetContents.setGeometry(QRect(0, 0, 1072, 376))
        self.verticalLayout_4 = QVBoxLayout(self.scrollAreaWidgetContents)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.recommend_playlist_gridLayout = QGridLayout()
        self.recommend_playlist_gridLayout.setObjectName(u"recommend_playlist_gridLayout")
        self.recommend_playlist_gridLayout.setHorizontalSpacing(9)
        self.recommend_playlist_gridLayout.setVerticalSpacing(15)

        self.verticalLayout_4.addLayout(self.recommend_playlist_gridLayout)

        self.recommend_playlist_scrollArea.setWidget(self.scrollAreaWidgetContents)

        self.verticalLayout_3.addWidget(self.recommend_playlist_scrollArea)

        self.content_stackedWidget.addWidget(self.recommend_playlist_page)
        self.recommend_music_page = QWidget()
        self.recommend_music_page.setObjectName(u"recommend_music_page")
        self.verticalLayout_9 = QVBoxLayout(self.recommend_music_page)
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.horizontalLayout_9 = QHBoxLayout()
        self.horizontalLayout_9.setSpacing(10)
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.horizontalSpacer_12 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_9.addItem(self.horizontalSpacer_12)

        self.title_lab_2 = QLabel(self.recommend_music_page)
        self.title_lab_2.setObjectName(u"title_lab_2")
        self.title_lab_2.setMinimumSize(QSize(200, 45))
        self.title_lab_2.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.title_lab_2.setWordWrap(False)

        self.horizontalLayout_9.addWidget(self.title_lab_2)

        self.horizontalSpacer_13 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_9.addItem(self.horizontalSpacer_13)


        self.verticalLayout_9.addLayout(self.horizontalLayout_9)

        self.recommend_music_scrollArea = QScrollArea(self.recommend_music_page)
        self.recommend_music_scrollArea.setObjectName(u"recommend_music_scrollArea")
        self.recommend_music_scrollArea.setWidgetResizable(True)
        self.scrollAreaWidgetContents_2 = QWidget()
        self.scrollAreaWidgetContents_2.setObjectName(u"scrollAreaWidgetContents_2")
        self.scrollAreaWidgetContents_2.setGeometry(QRect(0, 0, 90, 20))
        self.verticalLayout_8 = QVBoxLayout(self.scrollAreaWidgetContents_2)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.recommend_music_verticalLayout = QVBoxLayout()
        self.recommend_music_verticalLayout.setSpacing(15)
        self.recommend_music_verticalLayout.setObjectName(u"recommend_music_verticalLayout")
        self.verticalSpacer_6 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.recommend_music_verticalLayout.addItem(self.verticalSpacer_6)


        self.verticalLayout_8.addLayout(self.recommend_music_verticalLayout)

        self.recommend_music_scrollArea.setWidget(self.scrollAreaWidgetContents_2)

        self.verticalLayout_9.addWidget(self.recommend_music_scrollArea)

        self.content_stackedWidget.addWidget(self.recommend_music_page)
        self.search_page = QWidget()
        self.search_page.setObjectName(u"search_page")
        self.verticalLayout_13 = QVBoxLayout(self.search_page)
        self.verticalLayout_13.setSpacing(10)
        self.verticalLayout_13.setObjectName(u"verticalLayout_13")
        self.verticalLayout_13.setContentsMargins(-1, 20, -1, -1)
        self.horizontalLayout_12 = QHBoxLayout()
        self.horizontalLayout_12.setSpacing(15)
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.horizontalSpacer_16 = QSpacerItem(40, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_12.addItem(self.horizontalSpacer_16)

        self.search_lab = QLabel(self.search_page)
        self.search_lab.setObjectName(u"search_lab")

        self.horizontalLayout_12.addWidget(self.search_lab)

        self.horizontalSpacer_17 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_12.addItem(self.horizontalSpacer_17)

        self.search_lineEdit = QLineEdit(self.search_page)
        self.search_lineEdit.setObjectName(u"search_lineEdit")
        self.search_lineEdit.setMinimumSize(QSize(0, 30))
        self.search_lineEdit.setMaximumSize(QSize(16777215, 30))

        self.horizontalLayout_12.addWidget(self.search_lineEdit)

        self.sub_search_btn = QPushButton(self.search_page)
        self.sub_search_btn.setObjectName(u"sub_search_btn")
        self.sub_search_btn.setMinimumSize(QSize(30, 30))
        self.sub_search_btn.setMaximumSize(QSize(30, 30))

        self.horizontalLayout_12.addWidget(self.sub_search_btn)

        self.horizontalSpacer_22 = QSpacerItem(40, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_12.addItem(self.horizontalSpacer_22)

        self.horizontalLayout_12.setStretch(0, 1)
        self.horizontalLayout_12.setStretch(2, 1)

        self.verticalLayout_13.addLayout(self.horizontalLayout_12)

        self.search_scrollArea = QScrollArea(self.search_page)
        self.search_scrollArea.setObjectName(u"search_scrollArea")
        self.search_scrollArea.setWidgetResizable(True)
        self.scrollAreaWidgetContents_3 = QWidget()
        self.scrollAreaWidgetContents_3.setObjectName(u"scrollAreaWidgetContents_3")
        self.scrollAreaWidgetContents_3.setGeometry(QRect(0, 0, 90, 20))
        self.verticalLayout_10 = QVBoxLayout(self.scrollAreaWidgetContents_3)
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.search_verticalLayout = QVBoxLayout()
        self.search_verticalLayout.setSpacing(15)
        self.search_verticalLayout.setObjectName(u"search_verticalLayout")
        self.verticalSpacer_7 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.search_verticalLayout.addItem(self.verticalSpacer_7)


        self.verticalLayout_10.addLayout(self.search_verticalLayout)

        self.search_scrollArea.setWidget(self.scrollAreaWidgetContents_3)

        self.verticalLayout_13.addWidget(self.search_scrollArea)

        self.content_stackedWidget.addWidget(self.search_page)
        self.playlist_page = QWidget()
        self.playlist_page.setObjectName(u"playlist_page")
        self.verticalLayout_15 = QVBoxLayout(self.playlist_page)
        self.verticalLayout_15.setObjectName(u"verticalLayout_15")
        self.horizontalLayout_14 = QHBoxLayout()
        self.horizontalLayout_14.setObjectName(u"horizontalLayout_14")
        self.horizontalSpacer_20 = QSpacerItem(30, 90, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_14.addItem(self.horizontalSpacer_20)

        self.playlist_img_btn = QPushButton(self.playlist_page)
        self.playlist_img_btn.setObjectName(u"playlist_img_btn")
        self.playlist_img_btn.setMinimumSize(QSize(60, 60))
        self.playlist_img_btn.setMaximumSize(QSize(60, 60))
        self.playlist_img_btn.setCheckable(True)

        self.horizontalLayout_14.addWidget(self.playlist_img_btn)

        self.playlist_lab = QLabel(self.playlist_page)
        self.playlist_lab.setObjectName(u"playlist_lab")
        self.playlist_lab.setMinimumSize(QSize(200, 60))
        self.playlist_lab.setMaximumSize(QSize(16777215, 60))
        self.playlist_lab.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.playlist_lab.setWordWrap(True)

        self.horizontalLayout_14.addWidget(self.playlist_lab)

        self.horizontalSpacer_21 = QSpacerItem(30, 90, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_14.addItem(self.horizontalSpacer_21)


        self.verticalLayout_15.addLayout(self.horizontalLayout_14)

        self.playlist_music_scrollArea = QScrollArea(self.playlist_page)
        self.playlist_music_scrollArea.setObjectName(u"playlist_music_scrollArea")
        self.playlist_music_scrollArea.setWidgetResizable(True)
        self.scrollAreaWidgetContents_5 = QWidget()
        self.scrollAreaWidgetContents_5.setObjectName(u"scrollAreaWidgetContents_5")
        self.scrollAreaWidgetContents_5.setGeometry(QRect(0, 0, 90, 20))
        self.verticalLayout_14 = QVBoxLayout(self.scrollAreaWidgetContents_5)
        self.verticalLayout_14.setObjectName(u"verticalLayout_14")
        self.playlist_music_verticalLayout = QVBoxLayout()
        self.playlist_music_verticalLayout.setSpacing(15)
        self.playlist_music_verticalLayout.setObjectName(u"playlist_music_verticalLayout")
        self.verticalSpacer_10 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.playlist_music_verticalLayout.addItem(self.verticalSpacer_10)


        self.verticalLayout_14.addLayout(self.playlist_music_verticalLayout)

        self.playlist_music_scrollArea.setWidget(self.scrollAreaWidgetContents_5)

        self.verticalLayout_15.addWidget(self.playlist_music_scrollArea)

        self.content_stackedWidget.addWidget(self.playlist_page)
        self.lyric_page = QWidget()
        self.lyric_page.setObjectName(u"lyric_page")
        self.verticalLayout_12 = QVBoxLayout(self.lyric_page)
        self.verticalLayout_12.setSpacing(8)
        self.verticalLayout_12.setObjectName(u"verticalLayout_12")
        self.verticalLayout_12.setContentsMargins(-1, 20, -1, -1)
        self.horizontalLayout_11 = QHBoxLayout()
        self.horizontalLayout_11.setSpacing(10)
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
        self.horizontalSpacer_14 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_11.addItem(self.horizontalSpacer_14)

        self.music_name_display_lab = QLabel(self.lyric_page)
        self.music_name_display_lab.setObjectName(u"music_name_display_lab")
        self.music_name_display_lab.setMinimumSize(QSize(200, 45))
        self.music_name_display_lab.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.music_name_display_lab.setWordWrap(False)

        self.horizontalLayout_11.addWidget(self.music_name_display_lab)

        self.horizontalSpacer_15 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_11.addItem(self.horizontalSpacer_15)


        self.verticalLayout_12.addLayout(self.horizontalLayout_11)

        self.lyric_scrollArea = QScrollArea(self.lyric_page)
        self.lyric_scrollArea.setObjectName(u"lyric_scrollArea")
        self.lyric_scrollArea.setWidgetResizable(True)
        self.scrollAreaWidgetContents_4 = QWidget()
        self.scrollAreaWidgetContents_4.setObjectName(u"scrollAreaWidgetContents_4")
        self.scrollAreaWidgetContents_4.setGeometry(QRect(0, 0, 90, 35))
        self.verticalLayout_11 = QVBoxLayout(self.scrollAreaWidgetContents_4)
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")
        self.lyric_verticalLayout = QVBoxLayout()
        self.lyric_verticalLayout.setSpacing(15)
        self.lyric_verticalLayout.setObjectName(u"lyric_verticalLayout")
        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.lyric_verticalLayout.addItem(self.verticalSpacer)

        self.verticalSpacer_8 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.lyric_verticalLayout.addItem(self.verticalSpacer_8)


        self.verticalLayout_11.addLayout(self.lyric_verticalLayout)

        self.lyric_scrollArea.setWidget(self.scrollAreaWidgetContents_4)

        self.verticalLayout_12.addWidget(self.lyric_scrollArea)

        self.content_stackedWidget.addWidget(self.lyric_page)

        self.verticalLayout_7.addWidget(self.content_stackedWidget)

        self.db_widget = QWidget(self.main_widget)
        self.db_widget.setObjectName(u"db_widget")
        self.db_widget.setMinimumSize(QSize(0, 80))
        self.db_widget.setMaximumSize(QSize(16777215, 80))
        self.horizontalLayout_21 = QHBoxLayout(self.db_widget)
        self.horizontalLayout_21.setSpacing(16)
        self.horizontalLayout_21.setObjectName(u"horizontalLayout_21")
        self.horizontalSpacer_2 = QSpacerItem(88, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_21.addItem(self.horizontalSpacer_2)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setSpacing(4)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.progressBar_1 = AnimatedBar(self.db_widget)
        self.progressBar_1.setObjectName(u"progressBar_1")
        self.progressBar_1.setMinimumSize(QSize(8, 0))
        self.progressBar_1.setMaximumSize(QSize(8, 16777215))
        self.progressBar_1.setValue(0)
        self.progressBar_1.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_2.addWidget(self.progressBar_1)

        self.progressBar_2 = AnimatedBar(self.db_widget)
        self.progressBar_2.setObjectName(u"progressBar_2")
        self.progressBar_2.setMinimumSize(QSize(8, 0))
        self.progressBar_2.setMaximumSize(QSize(8, 16777215))
        self.progressBar_2.setValue(0)
        self.progressBar_2.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_2.addWidget(self.progressBar_2)

        self.progressBar_3 = AnimatedBar(self.db_widget)
        self.progressBar_3.setObjectName(u"progressBar_3")
        self.progressBar_3.setMinimumSize(QSize(8, 0))
        self.progressBar_3.setMaximumSize(QSize(8, 16777215))
        self.progressBar_3.setValue(0)
        self.progressBar_3.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_2.addWidget(self.progressBar_3)

        self.progressBar_4 = AnimatedBar(self.db_widget)
        self.progressBar_4.setObjectName(u"progressBar_4")
        self.progressBar_4.setMinimumSize(QSize(8, 0))
        self.progressBar_4.setMaximumSize(QSize(8, 16777215))
        self.progressBar_4.setValue(0)
        self.progressBar_4.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_2.addWidget(self.progressBar_4)

        self.progressBar_5 = AnimatedBar(self.db_widget)
        self.progressBar_5.setObjectName(u"progressBar_5")
        self.progressBar_5.setMinimumSize(QSize(8, 0))
        self.progressBar_5.setMaximumSize(QSize(8, 16777215))
        self.progressBar_5.setValue(0)
        self.progressBar_5.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_2.addWidget(self.progressBar_5)

        self.progressBar_6 = AnimatedBar(self.db_widget)
        self.progressBar_6.setObjectName(u"progressBar_6")
        self.progressBar_6.setMinimumSize(QSize(8, 0))
        self.progressBar_6.setMaximumSize(QSize(8, 16777215))
        self.progressBar_6.setValue(0)
        self.progressBar_6.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_2.addWidget(self.progressBar_6)

        self.progressBar_7 = AnimatedBar(self.db_widget)
        self.progressBar_7.setObjectName(u"progressBar_7")
        self.progressBar_7.setMinimumSize(QSize(8, 0))
        self.progressBar_7.setMaximumSize(QSize(8, 16777215))
        self.progressBar_7.setValue(0)
        self.progressBar_7.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_2.addWidget(self.progressBar_7)

        self.progressBar_8 = AnimatedBar(self.db_widget)
        self.progressBar_8.setObjectName(u"progressBar_8")
        self.progressBar_8.setMinimumSize(QSize(8, 0))
        self.progressBar_8.setMaximumSize(QSize(8, 16777215))
        self.progressBar_8.setValue(0)
        self.progressBar_8.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_2.addWidget(self.progressBar_8)

        self.progressBar_9 = AnimatedBar(self.db_widget)
        self.progressBar_9.setObjectName(u"progressBar_9")
        self.progressBar_9.setMinimumSize(QSize(8, 0))
        self.progressBar_9.setMaximumSize(QSize(8, 16777215))
        self.progressBar_9.setValue(0)
        self.progressBar_9.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_2.addWidget(self.progressBar_9)

        self.progressBar_10 = AnimatedBar(self.db_widget)
        self.progressBar_10.setObjectName(u"progressBar_10")
        self.progressBar_10.setMinimumSize(QSize(8, 0))
        self.progressBar_10.setMaximumSize(QSize(8, 16777215))
        self.progressBar_10.setValue(0)
        self.progressBar_10.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_2.addWidget(self.progressBar_10)


        self.horizontalLayout_21.addLayout(self.horizontalLayout_2)

        self.horizontalLayout_15 = QHBoxLayout()
        self.horizontalLayout_15.setSpacing(4)
        self.horizontalLayout_15.setObjectName(u"horizontalLayout_15")
        self.progressBar_11 = AnimatedBar(self.db_widget)
        self.progressBar_11.setObjectName(u"progressBar_11")
        self.progressBar_11.setMinimumSize(QSize(8, 0))
        self.progressBar_11.setMaximumSize(QSize(8, 16777215))
        self.progressBar_11.setValue(0)
        self.progressBar_11.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_15.addWidget(self.progressBar_11)

        self.progressBar_12 = AnimatedBar(self.db_widget)
        self.progressBar_12.setObjectName(u"progressBar_12")
        self.progressBar_12.setMinimumSize(QSize(8, 0))
        self.progressBar_12.setMaximumSize(QSize(8, 16777215))
        self.progressBar_12.setValue(0)
        self.progressBar_12.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_15.addWidget(self.progressBar_12)

        self.progressBar_13 = AnimatedBar(self.db_widget)
        self.progressBar_13.setObjectName(u"progressBar_13")
        self.progressBar_13.setMinimumSize(QSize(8, 0))
        self.progressBar_13.setMaximumSize(QSize(8, 16777215))
        self.progressBar_13.setValue(0)
        self.progressBar_13.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_15.addWidget(self.progressBar_13)

        self.progressBar_14 = AnimatedBar(self.db_widget)
        self.progressBar_14.setObjectName(u"progressBar_14")
        self.progressBar_14.setMinimumSize(QSize(8, 0))
        self.progressBar_14.setMaximumSize(QSize(8, 16777215))
        self.progressBar_14.setValue(0)
        self.progressBar_14.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_15.addWidget(self.progressBar_14)

        self.progressBar_15 = AnimatedBar(self.db_widget)
        self.progressBar_15.setObjectName(u"progressBar_15")
        self.progressBar_15.setMinimumSize(QSize(8, 0))
        self.progressBar_15.setMaximumSize(QSize(8, 16777215))
        self.progressBar_15.setValue(0)
        self.progressBar_15.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_15.addWidget(self.progressBar_15)

        self.progressBar_16 = AnimatedBar(self.db_widget)
        self.progressBar_16.setObjectName(u"progressBar_16")
        self.progressBar_16.setMinimumSize(QSize(8, 0))
        self.progressBar_16.setMaximumSize(QSize(8, 16777215))
        self.progressBar_16.setValue(0)
        self.progressBar_16.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_15.addWidget(self.progressBar_16)

        self.progressBar_17 = AnimatedBar(self.db_widget)
        self.progressBar_17.setObjectName(u"progressBar_17")
        self.progressBar_17.setMinimumSize(QSize(8, 0))
        self.progressBar_17.setMaximumSize(QSize(8, 16777215))
        self.progressBar_17.setValue(0)
        self.progressBar_17.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_15.addWidget(self.progressBar_17)

        self.progressBar_18 = AnimatedBar(self.db_widget)
        self.progressBar_18.setObjectName(u"progressBar_18")
        self.progressBar_18.setMinimumSize(QSize(8, 0))
        self.progressBar_18.setMaximumSize(QSize(8, 16777215))
        self.progressBar_18.setValue(0)
        self.progressBar_18.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_15.addWidget(self.progressBar_18)

        self.progressBar_19 = AnimatedBar(self.db_widget)
        self.progressBar_19.setObjectName(u"progressBar_19")
        self.progressBar_19.setMinimumSize(QSize(8, 0))
        self.progressBar_19.setMaximumSize(QSize(8, 16777215))
        self.progressBar_19.setValue(0)
        self.progressBar_19.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_15.addWidget(self.progressBar_19)

        self.progressBar_20 = AnimatedBar(self.db_widget)
        self.progressBar_20.setObjectName(u"progressBar_20")
        self.progressBar_20.setMinimumSize(QSize(8, 0))
        self.progressBar_20.setMaximumSize(QSize(8, 16777215))
        self.progressBar_20.setValue(0)
        self.progressBar_20.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_15.addWidget(self.progressBar_20)


        self.horizontalLayout_21.addLayout(self.horizontalLayout_15)

        self.horizontalLayout_16 = QHBoxLayout()
        self.horizontalLayout_16.setSpacing(4)
        self.horizontalLayout_16.setObjectName(u"horizontalLayout_16")
        self.progressBar_21 = AnimatedBar(self.db_widget)
        self.progressBar_21.setObjectName(u"progressBar_21")
        self.progressBar_21.setMinimumSize(QSize(8, 0))
        self.progressBar_21.setMaximumSize(QSize(8, 16777215))
        self.progressBar_21.setValue(0)
        self.progressBar_21.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_16.addWidget(self.progressBar_21)

        self.progressBar_22 = AnimatedBar(self.db_widget)
        self.progressBar_22.setObjectName(u"progressBar_22")
        self.progressBar_22.setMinimumSize(QSize(8, 0))
        self.progressBar_22.setMaximumSize(QSize(8, 16777215))
        self.progressBar_22.setValue(0)
        self.progressBar_22.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_16.addWidget(self.progressBar_22)

        self.progressBar_23 = AnimatedBar(self.db_widget)
        self.progressBar_23.setObjectName(u"progressBar_23")
        self.progressBar_23.setMinimumSize(QSize(8, 0))
        self.progressBar_23.setMaximumSize(QSize(8, 16777215))
        self.progressBar_23.setValue(0)
        self.progressBar_23.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_16.addWidget(self.progressBar_23)

        self.progressBar_24 = AnimatedBar(self.db_widget)
        self.progressBar_24.setObjectName(u"progressBar_24")
        self.progressBar_24.setMinimumSize(QSize(8, 0))
        self.progressBar_24.setMaximumSize(QSize(8, 16777215))
        self.progressBar_24.setValue(0)
        self.progressBar_24.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_16.addWidget(self.progressBar_24)

        self.progressBar_25 = AnimatedBar(self.db_widget)
        self.progressBar_25.setObjectName(u"progressBar_25")
        self.progressBar_25.setMinimumSize(QSize(8, 0))
        self.progressBar_25.setMaximumSize(QSize(8, 16777215))
        self.progressBar_25.setValue(0)
        self.progressBar_25.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_16.addWidget(self.progressBar_25)

        self.progressBar_26 = AnimatedBar(self.db_widget)
        self.progressBar_26.setObjectName(u"progressBar_26")
        self.progressBar_26.setMinimumSize(QSize(8, 0))
        self.progressBar_26.setMaximumSize(QSize(8, 16777215))
        self.progressBar_26.setValue(0)
        self.progressBar_26.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_16.addWidget(self.progressBar_26)

        self.progressBar_27 = AnimatedBar(self.db_widget)
        self.progressBar_27.setObjectName(u"progressBar_27")
        self.progressBar_27.setMinimumSize(QSize(8, 0))
        self.progressBar_27.setMaximumSize(QSize(8, 16777215))
        self.progressBar_27.setValue(0)
        self.progressBar_27.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_16.addWidget(self.progressBar_27)

        self.progressBar_28 = AnimatedBar(self.db_widget)
        self.progressBar_28.setObjectName(u"progressBar_28")
        self.progressBar_28.setMinimumSize(QSize(8, 0))
        self.progressBar_28.setMaximumSize(QSize(8, 16777215))
        self.progressBar_28.setValue(0)
        self.progressBar_28.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_16.addWidget(self.progressBar_28)

        self.progressBar_29 = AnimatedBar(self.db_widget)
        self.progressBar_29.setObjectName(u"progressBar_29")
        self.progressBar_29.setMinimumSize(QSize(8, 0))
        self.progressBar_29.setMaximumSize(QSize(8, 16777215))
        self.progressBar_29.setValue(0)
        self.progressBar_29.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_16.addWidget(self.progressBar_29)

        self.progressBar_30 = AnimatedBar(self.db_widget)
        self.progressBar_30.setObjectName(u"progressBar_30")
        self.progressBar_30.setMinimumSize(QSize(8, 0))
        self.progressBar_30.setMaximumSize(QSize(8, 16777215))
        self.progressBar_30.setValue(0)
        self.progressBar_30.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_16.addWidget(self.progressBar_30)


        self.horizontalLayout_21.addLayout(self.horizontalLayout_16)

        self.horizontalLayout_17 = QHBoxLayout()
        self.horizontalLayout_17.setSpacing(4)
        self.horizontalLayout_17.setObjectName(u"horizontalLayout_17")
        self.progressBar_31 = AnimatedBar(self.db_widget)
        self.progressBar_31.setObjectName(u"progressBar_31")
        self.progressBar_31.setMinimumSize(QSize(8, 0))
        self.progressBar_31.setMaximumSize(QSize(8, 16777215))
        self.progressBar_31.setValue(0)
        self.progressBar_31.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_17.addWidget(self.progressBar_31)

        self.progressBar_32 = AnimatedBar(self.db_widget)
        self.progressBar_32.setObjectName(u"progressBar_32")
        self.progressBar_32.setMinimumSize(QSize(8, 0))
        self.progressBar_32.setMaximumSize(QSize(8, 16777215))
        self.progressBar_32.setValue(0)
        self.progressBar_32.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_17.addWidget(self.progressBar_32)

        self.progressBar_33 = AnimatedBar(self.db_widget)
        self.progressBar_33.setObjectName(u"progressBar_33")
        self.progressBar_33.setMinimumSize(QSize(8, 0))
        self.progressBar_33.setMaximumSize(QSize(8, 16777215))
        self.progressBar_33.setValue(0)
        self.progressBar_33.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_17.addWidget(self.progressBar_33)

        self.progressBar_34 = AnimatedBar(self.db_widget)
        self.progressBar_34.setObjectName(u"progressBar_34")
        self.progressBar_34.setMinimumSize(QSize(8, 0))
        self.progressBar_34.setMaximumSize(QSize(8, 16777215))
        self.progressBar_34.setValue(0)
        self.progressBar_34.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_17.addWidget(self.progressBar_34)

        self.progressBar_35 = AnimatedBar(self.db_widget)
        self.progressBar_35.setObjectName(u"progressBar_35")
        self.progressBar_35.setMinimumSize(QSize(8, 0))
        self.progressBar_35.setMaximumSize(QSize(8, 16777215))
        self.progressBar_35.setValue(0)
        self.progressBar_35.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_17.addWidget(self.progressBar_35)

        self.progressBar_36 = AnimatedBar(self.db_widget)
        self.progressBar_36.setObjectName(u"progressBar_36")
        self.progressBar_36.setMinimumSize(QSize(8, 0))
        self.progressBar_36.setMaximumSize(QSize(8, 16777215))
        self.progressBar_36.setValue(0)
        self.progressBar_36.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_17.addWidget(self.progressBar_36)

        self.progressBar_37 = AnimatedBar(self.db_widget)
        self.progressBar_37.setObjectName(u"progressBar_37")
        self.progressBar_37.setMinimumSize(QSize(8, 0))
        self.progressBar_37.setMaximumSize(QSize(8, 16777215))
        self.progressBar_37.setValue(0)
        self.progressBar_37.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_17.addWidget(self.progressBar_37)

        self.progressBar_38 = AnimatedBar(self.db_widget)
        self.progressBar_38.setObjectName(u"progressBar_38")
        self.progressBar_38.setMinimumSize(QSize(8, 0))
        self.progressBar_38.setMaximumSize(QSize(8, 16777215))
        self.progressBar_38.setValue(0)
        self.progressBar_38.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_17.addWidget(self.progressBar_38)

        self.progressBar_39 = AnimatedBar(self.db_widget)
        self.progressBar_39.setObjectName(u"progressBar_39")
        self.progressBar_39.setMinimumSize(QSize(8, 0))
        self.progressBar_39.setMaximumSize(QSize(8, 16777215))
        self.progressBar_39.setValue(0)
        self.progressBar_39.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_17.addWidget(self.progressBar_39)

        self.progressBar_40 = AnimatedBar(self.db_widget)
        self.progressBar_40.setObjectName(u"progressBar_40")
        self.progressBar_40.setMinimumSize(QSize(8, 0))
        self.progressBar_40.setMaximumSize(QSize(8, 16777215))
        self.progressBar_40.setValue(0)
        self.progressBar_40.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_17.addWidget(self.progressBar_40)


        self.horizontalLayout_21.addLayout(self.horizontalLayout_17)

        self.horizontalLayout_18 = QHBoxLayout()
        self.horizontalLayout_18.setSpacing(4)
        self.horizontalLayout_18.setObjectName(u"horizontalLayout_18")
        self.progressBar_41 = AnimatedBar(self.db_widget)
        self.progressBar_41.setObjectName(u"progressBar_41")
        self.progressBar_41.setMinimumSize(QSize(8, 0))
        self.progressBar_41.setMaximumSize(QSize(8, 16777215))
        self.progressBar_41.setValue(0)
        self.progressBar_41.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_18.addWidget(self.progressBar_41)

        self.progressBar_42 = AnimatedBar(self.db_widget)
        self.progressBar_42.setObjectName(u"progressBar_42")
        self.progressBar_42.setMinimumSize(QSize(8, 0))
        self.progressBar_42.setMaximumSize(QSize(8, 16777215))
        self.progressBar_42.setValue(0)
        self.progressBar_42.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_18.addWidget(self.progressBar_42)

        self.progressBar_43 = AnimatedBar(self.db_widget)
        self.progressBar_43.setObjectName(u"progressBar_43")
        self.progressBar_43.setMinimumSize(QSize(8, 0))
        self.progressBar_43.setMaximumSize(QSize(8, 16777215))
        self.progressBar_43.setValue(0)
        self.progressBar_43.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_18.addWidget(self.progressBar_43)

        self.progressBar_44 = AnimatedBar(self.db_widget)
        self.progressBar_44.setObjectName(u"progressBar_44")
        self.progressBar_44.setMinimumSize(QSize(8, 0))
        self.progressBar_44.setMaximumSize(QSize(8, 16777215))
        self.progressBar_44.setValue(0)
        self.progressBar_44.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_18.addWidget(self.progressBar_44)

        self.progressBar_45 = AnimatedBar(self.db_widget)
        self.progressBar_45.setObjectName(u"progressBar_45")
        self.progressBar_45.setMinimumSize(QSize(8, 0))
        self.progressBar_45.setMaximumSize(QSize(8, 16777215))
        self.progressBar_45.setValue(0)
        self.progressBar_45.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_18.addWidget(self.progressBar_45)

        self.progressBar_46 = AnimatedBar(self.db_widget)
        self.progressBar_46.setObjectName(u"progressBar_46")
        self.progressBar_46.setMinimumSize(QSize(8, 0))
        self.progressBar_46.setMaximumSize(QSize(8, 16777215))
        self.progressBar_46.setValue(0)
        self.progressBar_46.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_18.addWidget(self.progressBar_46)

        self.progressBar_47 = AnimatedBar(self.db_widget)
        self.progressBar_47.setObjectName(u"progressBar_47")
        self.progressBar_47.setMinimumSize(QSize(8, 0))
        self.progressBar_47.setMaximumSize(QSize(8, 16777215))
        self.progressBar_47.setValue(0)
        self.progressBar_47.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_18.addWidget(self.progressBar_47)

        self.progressBar_48 = AnimatedBar(self.db_widget)
        self.progressBar_48.setObjectName(u"progressBar_48")
        self.progressBar_48.setMinimumSize(QSize(8, 0))
        self.progressBar_48.setMaximumSize(QSize(8, 16777215))
        self.progressBar_48.setValue(0)
        self.progressBar_48.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_18.addWidget(self.progressBar_48)

        self.progressBar_49 = AnimatedBar(self.db_widget)
        self.progressBar_49.setObjectName(u"progressBar_49")
        self.progressBar_49.setMinimumSize(QSize(8, 0))
        self.progressBar_49.setMaximumSize(QSize(8, 16777215))
        self.progressBar_49.setValue(0)
        self.progressBar_49.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_18.addWidget(self.progressBar_49)

        self.progressBar_50 = AnimatedBar(self.db_widget)
        self.progressBar_50.setObjectName(u"progressBar_50")
        self.progressBar_50.setMinimumSize(QSize(8, 0))
        self.progressBar_50.setMaximumSize(QSize(8, 16777215))
        self.progressBar_50.setValue(0)
        self.progressBar_50.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_18.addWidget(self.progressBar_50)


        self.horizontalLayout_21.addLayout(self.horizontalLayout_18)

        self.horizontalLayout_19 = QHBoxLayout()
        self.horizontalLayout_19.setSpacing(4)
        self.horizontalLayout_19.setObjectName(u"horizontalLayout_19")
        self.progressBar_51 = AnimatedBar(self.db_widget)
        self.progressBar_51.setObjectName(u"progressBar_51")
        self.progressBar_51.setMinimumSize(QSize(8, 0))
        self.progressBar_51.setMaximumSize(QSize(8, 16777215))
        self.progressBar_51.setValue(0)
        self.progressBar_51.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_19.addWidget(self.progressBar_51)

        self.progressBar_52 = AnimatedBar(self.db_widget)
        self.progressBar_52.setObjectName(u"progressBar_52")
        self.progressBar_52.setMinimumSize(QSize(8, 0))
        self.progressBar_52.setMaximumSize(QSize(8, 16777215))
        self.progressBar_52.setValue(0)
        self.progressBar_52.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_19.addWidget(self.progressBar_52)

        self.progressBar_53 = AnimatedBar(self.db_widget)
        self.progressBar_53.setObjectName(u"progressBar_53")
        self.progressBar_53.setMinimumSize(QSize(8, 0))
        self.progressBar_53.setMaximumSize(QSize(8, 16777215))
        self.progressBar_53.setValue(0)
        self.progressBar_53.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_19.addWidget(self.progressBar_53)

        self.progressBar_54 = AnimatedBar(self.db_widget)
        self.progressBar_54.setObjectName(u"progressBar_54")
        self.progressBar_54.setMinimumSize(QSize(8, 0))
        self.progressBar_54.setMaximumSize(QSize(8, 16777215))
        self.progressBar_54.setValue(0)
        self.progressBar_54.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_19.addWidget(self.progressBar_54)

        self.progressBar_55 = AnimatedBar(self.db_widget)
        self.progressBar_55.setObjectName(u"progressBar_55")
        self.progressBar_55.setMinimumSize(QSize(8, 0))
        self.progressBar_55.setMaximumSize(QSize(8, 16777215))
        self.progressBar_55.setValue(0)
        self.progressBar_55.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_19.addWidget(self.progressBar_55)

        self.progressBar_56 = AnimatedBar(self.db_widget)
        self.progressBar_56.setObjectName(u"progressBar_56")
        self.progressBar_56.setMinimumSize(QSize(8, 0))
        self.progressBar_56.setMaximumSize(QSize(8, 16777215))
        self.progressBar_56.setValue(0)
        self.progressBar_56.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_19.addWidget(self.progressBar_56)

        self.progressBar_57 = AnimatedBar(self.db_widget)
        self.progressBar_57.setObjectName(u"progressBar_57")
        self.progressBar_57.setMinimumSize(QSize(8, 0))
        self.progressBar_57.setMaximumSize(QSize(8, 16777215))
        self.progressBar_57.setValue(0)
        self.progressBar_57.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_19.addWidget(self.progressBar_57)

        self.progressBar_58 = AnimatedBar(self.db_widget)
        self.progressBar_58.setObjectName(u"progressBar_58")
        self.progressBar_58.setMinimumSize(QSize(8, 0))
        self.progressBar_58.setMaximumSize(QSize(8, 16777215))
        self.progressBar_58.setValue(0)
        self.progressBar_58.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_19.addWidget(self.progressBar_58)

        self.progressBar_59 = AnimatedBar(self.db_widget)
        self.progressBar_59.setObjectName(u"progressBar_59")
        self.progressBar_59.setMinimumSize(QSize(8, 0))
        self.progressBar_59.setMaximumSize(QSize(8, 16777215))
        self.progressBar_59.setValue(0)
        self.progressBar_59.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_19.addWidget(self.progressBar_59)

        self.progressBar_60 = AnimatedBar(self.db_widget)
        self.progressBar_60.setObjectName(u"progressBar_60")
        self.progressBar_60.setMinimumSize(QSize(8, 0))
        self.progressBar_60.setMaximumSize(QSize(8, 16777215))
        self.progressBar_60.setValue(0)
        self.progressBar_60.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_19.addWidget(self.progressBar_60)


        self.horizontalLayout_21.addLayout(self.horizontalLayout_19)

        self.horizontalLayout_20 = QHBoxLayout()
        self.horizontalLayout_20.setSpacing(4)
        self.horizontalLayout_20.setObjectName(u"horizontalLayout_20")
        self.progressBar_61 = AnimatedBar(self.db_widget)
        self.progressBar_61.setObjectName(u"progressBar_61")
        self.progressBar_61.setMinimumSize(QSize(8, 0))
        self.progressBar_61.setMaximumSize(QSize(8, 16777215))
        self.progressBar_61.setValue(0)
        self.progressBar_61.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_20.addWidget(self.progressBar_61)

        self.progressBar_62 = AnimatedBar(self.db_widget)
        self.progressBar_62.setObjectName(u"progressBar_62")
        self.progressBar_62.setMinimumSize(QSize(8, 0))
        self.progressBar_62.setMaximumSize(QSize(8, 16777215))
        self.progressBar_62.setValue(0)
        self.progressBar_62.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_20.addWidget(self.progressBar_62)

        self.progressBar_63 = AnimatedBar(self.db_widget)
        self.progressBar_63.setObjectName(u"progressBar_63")
        self.progressBar_63.setMinimumSize(QSize(8, 0))
        self.progressBar_63.setMaximumSize(QSize(8, 16777215))
        self.progressBar_63.setValue(0)
        self.progressBar_63.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_20.addWidget(self.progressBar_63)

        self.progressBar_64 = AnimatedBar(self.db_widget)
        self.progressBar_64.setObjectName(u"progressBar_64")
        self.progressBar_64.setMinimumSize(QSize(8, 0))
        self.progressBar_64.setMaximumSize(QSize(8, 16777215))
        self.progressBar_64.setValue(0)
        self.progressBar_64.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_20.addWidget(self.progressBar_64)

        self.progressBar_65 = AnimatedBar(self.db_widget)
        self.progressBar_65.setObjectName(u"progressBar_65")
        self.progressBar_65.setMinimumSize(QSize(8, 0))
        self.progressBar_65.setMaximumSize(QSize(8, 16777215))
        self.progressBar_65.setValue(0)
        self.progressBar_65.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_20.addWidget(self.progressBar_65)

        self.progressBar_66 = AnimatedBar(self.db_widget)
        self.progressBar_66.setObjectName(u"progressBar_66")
        self.progressBar_66.setMinimumSize(QSize(8, 0))
        self.progressBar_66.setMaximumSize(QSize(8, 16777215))
        self.progressBar_66.setValue(0)
        self.progressBar_66.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_20.addWidget(self.progressBar_66)

        self.progressBar_67 = AnimatedBar(self.db_widget)
        self.progressBar_67.setObjectName(u"progressBar_67")
        self.progressBar_67.setMinimumSize(QSize(8, 0))
        self.progressBar_67.setMaximumSize(QSize(8, 16777215))
        self.progressBar_67.setValue(0)
        self.progressBar_67.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_20.addWidget(self.progressBar_67)

        self.progressBar_68 = AnimatedBar(self.db_widget)
        self.progressBar_68.setObjectName(u"progressBar_68")
        self.progressBar_68.setMinimumSize(QSize(8, 0))
        self.progressBar_68.setMaximumSize(QSize(8, 16777215))
        self.progressBar_68.setValue(0)
        self.progressBar_68.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_20.addWidget(self.progressBar_68)

        self.progressBar_69 = AnimatedBar(self.db_widget)
        self.progressBar_69.setObjectName(u"progressBar_69")
        self.progressBar_69.setMinimumSize(QSize(8, 0))
        self.progressBar_69.setMaximumSize(QSize(8, 16777215))
        self.progressBar_69.setValue(0)
        self.progressBar_69.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_20.addWidget(self.progressBar_69)

        self.progressBar_70 = AnimatedBar(self.db_widget)
        self.progressBar_70.setObjectName(u"progressBar_70")
        self.progressBar_70.setMinimumSize(QSize(8, 0))
        self.progressBar_70.setMaximumSize(QSize(8, 16777215))
        self.progressBar_70.setValue(0)
        self.progressBar_70.setOrientation(Qt.Orientation.Vertical)

        self.horizontalLayout_20.addWidget(self.progressBar_70)


        self.horizontalLayout_21.addLayout(self.horizontalLayout_20)

        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_21.addItem(self.horizontalSpacer_3)


        self.verticalLayout_7.addWidget(self.db_widget)

        self.play_widget = QWidget(self.main_widget)
        self.play_widget.setObjectName(u"play_widget")
        self.play_widget.setMinimumSize(QSize(0, 140))
        self.play_widget.setMaximumSize(QSize(16777215, 140))
        self.horizontalLayout_10 = QHBoxLayout(self.play_widget)
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.horizontalSpacer_8 = QSpacerItem(25, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_10.addItem(self.horizontalSpacer_8)

        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setSpacing(15)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.music_img_btn = QPushButton(self.play_widget)
        self.music_img_btn.setObjectName(u"music_img_btn")
        self.music_img_btn.setMinimumSize(QSize(60, 60))
        self.music_img_btn.setMaximumSize(QSize(60, 60))

        self.horizontalLayout_5.addWidget(self.music_img_btn)

        self.verticalLayout_5 = QVBoxLayout()
        self.verticalLayout_5.setSpacing(5)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_5.addItem(self.verticalSpacer_2)

        self.music_name_lab = QLabel(self.play_widget)
        self.music_name_lab.setObjectName(u"music_name_lab")
        self.music_name_lab.setMinimumSize(QSize(250, 30))
        self.music_name_lab.setMaximumSize(QSize(250, 30))

        self.verticalLayout_5.addWidget(self.music_name_lab)

        self.artist_lab = QLabel(self.play_widget)
        self.artist_lab.setObjectName(u"artist_lab")
        self.artist_lab.setMinimumSize(QSize(250, 25))
        self.artist_lab.setMaximumSize(QSize(250, 25))

        self.verticalLayout_5.addWidget(self.artist_lab)

        self.verticalSpacer_3 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_5.addItem(self.verticalSpacer_3)


        self.horizontalLayout_5.addLayout(self.verticalLayout_5)


        self.horizontalLayout_10.addLayout(self.horizontalLayout_5)

        self.horizontalSpacer_9 = QSpacerItem(70, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_10.addItem(self.horizontalSpacer_9)

        self.verticalLayout_6 = QVBoxLayout()
        self.verticalLayout_6.setSpacing(6)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.verticalSpacer_5 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_6.addItem(self.verticalSpacer_5)

        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setSpacing(15)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.download_btn = QPushButton(self.play_widget)
        self.download_btn.setObjectName(u"download_btn")
        self.download_btn.setMinimumSize(QSize(35, 35))
        self.download_btn.setMaximumSize(QSize(35, 35))

        self.horizontalLayout_6.addWidget(self.download_btn)

        self.prev_btn = QPushButton(self.play_widget)
        self.prev_btn.setObjectName(u"prev_btn")
        self.prev_btn.setMinimumSize(QSize(35, 35))
        self.prev_btn.setMaximumSize(QSize(35, 35))

        self.horizontalLayout_6.addWidget(self.prev_btn)

        self.play_btn = QPushButton(self.play_widget)
        self.play_btn.setObjectName(u"play_btn")
        self.play_btn.setMinimumSize(QSize(35, 35))
        self.play_btn.setMaximumSize(QSize(35, 35))

        self.horizontalLayout_6.addWidget(self.play_btn)

        self.next_btn = QPushButton(self.play_widget)
        self.next_btn.setObjectName(u"next_btn")
        self.next_btn.setMinimumSize(QSize(35, 35))
        self.next_btn.setMaximumSize(QSize(35, 35))

        self.horizontalLayout_6.addWidget(self.next_btn)

        self.repeat_btn = QPushButton(self.play_widget)
        self.repeat_btn.setObjectName(u"repeat_btn")
        self.repeat_btn.setMinimumSize(QSize(35, 35))
        self.repeat_btn.setMaximumSize(QSize(35, 35))

        self.horizontalLayout_6.addWidget(self.repeat_btn)


        self.verticalLayout_6.addLayout(self.horizontalLayout_6)

        self.verticalSpacer_9 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_6.addItem(self.verticalSpacer_9)

        self.horizontalLayout_8 = QHBoxLayout()
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.duration_now_lab = QLabel(self.play_widget)
        self.duration_now_lab.setObjectName(u"duration_now_lab")
        self.duration_now_lab.setMinimumSize(QSize(70, 30))
        self.duration_now_lab.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_8.addWidget(self.duration_now_lab)

        self.music_time_slider = MusicTimeSlider(self.play_widget)
        self.music_time_slider.setObjectName(u"music_time_slider")
        self.music_time_slider.setMinimumSize(QSize(250, 30))
        self.music_time_slider.setValue(0)
        self.music_time_slider.setTracking(True)
        self.music_time_slider.setOrientation(Qt.Orientation.Horizontal)

        self.horizontalLayout_8.addWidget(self.music_time_slider)

        self.duration_all_lab = QLabel(self.play_widget)
        self.duration_all_lab.setObjectName(u"duration_all_lab")
        self.duration_all_lab.setMinimumSize(QSize(70, 30))
        self.duration_all_lab.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_8.addWidget(self.duration_all_lab)


        self.verticalLayout_6.addLayout(self.horizontalLayout_8)

        self.verticalSpacer_4 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_6.addItem(self.verticalSpacer_4)


        self.horizontalLayout_10.addLayout(self.verticalLayout_6)

        self.horizontalSpacer_10 = QSpacerItem(69, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_10.addItem(self.horizontalSpacer_10)

        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setSpacing(15)
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.volume_btn = QPushButton(self.play_widget)
        self.volume_btn.setObjectName(u"volume_btn")
        self.volume_btn.setMinimumSize(QSize(25, 25))
        self.volume_btn.setMaximumSize(QSize(25, 25))

        self.horizontalLayout_7.addWidget(self.volume_btn)

        self.volume_slider = QSlider(self.play_widget)
        self.volume_slider.setObjectName(u"volume_slider")
        self.volume_slider.setMinimumSize(QSize(90, 0))
        self.volume_slider.setMaximumSize(QSize(90, 16777215))
        self.volume_slider.setValue(70)
        self.volume_slider.setOrientation(Qt.Orientation.Horizontal)

        self.horizontalLayout_7.addWidget(self.volume_slider)

        self.mini_btn = QPushButton(self.play_widget)
        self.mini_btn.setObjectName(u"mini_btn")
        self.mini_btn.setMinimumSize(QSize(30, 30))
        self.mini_btn.setMaximumSize(QSize(30, 30))

        self.horizontalLayout_7.addWidget(self.mini_btn)


        self.horizontalLayout_10.addLayout(self.horizontalLayout_7)

        self.horizontalSpacer_11 = QSpacerItem(35, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_10.addItem(self.horizontalSpacer_11)


        self.verticalLayout_7.addWidget(self.play_widget)


        self.verticalLayout.addWidget(self.main_widget)


        self.retranslateUi(main)
        self.min_btn.clicked.connect(main.showMinimized)
        self.close_btn.clicked.connect(main.close)

        self.content_stackedWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(main)
    # setupUi

    def retranslateUi(self, main):
        main.setWindowTitle(QCoreApplication.translate("main", u"Form", None))
        self.user_img_btn.setText("")
        self.user_img_btn.setProperty("title", QCoreApplication.translate("main", u"-1", None))
        self.user_name_lab.setText(QCoreApplication.translate("main", u"\u672a\u767b\u5f55", None))
        self.net_btn.setText("")
        self.net_btn.setProperty("title", QCoreApplication.translate("main", u"-1", None))
        self.settings_btn.setText("")
        self.settings_btn.setProperty("title", QCoreApplication.translate("main", u"-1", None))
        self.min_btn.setText("")
        self.min_btn.setProperty("title", QCoreApplication.translate("main", u"0", None))
        self.close_btn.setText("")
        self.close_btn.setProperty("title", QCoreApplication.translate("main", u"0", None))
        self.recommend_playlist_btn.setText(QCoreApplication.translate("main", u"\u63a8\u8350\u6b4c\u5355", None))
        self.recommend_playlist_btn.setProperty("page", QCoreApplication.translate("main", u"0", None))
        self.recommend_music_btn.setText(QCoreApplication.translate("main", u"\u6bcf\u65e5\u63a8\u8350", None))
        self.recommend_music_btn.setProperty("page", QCoreApplication.translate("main", u"0", None))
        self.search_btn.setText(QCoreApplication.translate("main", u"\u641c\u7d22", None))
        self.search_btn.setProperty("page", QCoreApplication.translate("main", u"0", None))
        self.playlist_music_btn.setText(QCoreApplication.translate("main", u"\u6b4c\u5355\u97f3\u4e50", None))
        self.playlist_music_btn.setProperty("page", QCoreApplication.translate("main", u"0", None))
        self.playpage_btn.setText(QCoreApplication.translate("main", u"\u64ad\u653e\u9875\u9762", None))
        self.playpage_btn.setProperty("page", QCoreApplication.translate("main", u"0", None))
        self.title_lab_1.setText(QCoreApplication.translate("main", u"<b>\u63a8 \u8350 \u6b4c \u5355</b>", None))
        self.title_lab_1.setProperty("title", QCoreApplication.translate("main", u"0", None))
        self.style_all_btn.setText(QCoreApplication.translate("main", u"\u5168\u90e8", None))
        self.style_all_btn.setProperty("btn", QCoreApplication.translate("main", u"-1", None))
        self.style_popular_btn.setText(QCoreApplication.translate("main", u"\u6d41\u884c", None))
        self.style_popular_btn.setProperty("btn", QCoreApplication.translate("main", u"-1", None))
        self.style_ballad_btn.setText(QCoreApplication.translate("main", u"\u6c11\u8c23", None))
        self.style_ballad_btn.setProperty("btn", QCoreApplication.translate("main", u"-1", None))
        self.style_light_btn.setText(QCoreApplication.translate("main", u"\u8f7b\u97f3\u4e50", None))
        self.style_light_btn.setProperty("btn", QCoreApplication.translate("main", u"-1", None))
        self.style_learn_btn.setText(QCoreApplication.translate("main", u"\u5b66\u4e60", None))
        self.style_learn_btn.setProperty("btn", QCoreApplication.translate("main", u"-1", None))
        self.style_sport_btn.setText(QCoreApplication.translate("main", u"\u8fd0\u52a8", None))
        self.style_sport_btn.setProperty("btn", QCoreApplication.translate("main", u"-1", None))
        self.style_driving_btn.setText(QCoreApplication.translate("main", u"\u9a7e\u8f66", None))
        self.style_driving_btn.setProperty("btn", QCoreApplication.translate("main", u"-1", None))
        self.title_lab_2.setText(QCoreApplication.translate("main", u"<html><head/><body><p><span style=\" font-weight:700;\">\u7f51 \u6613 \u4e91 \u65e5 \u63a8</span></p></body></html>", None))
        self.title_lab_2.setProperty("title", QCoreApplication.translate("main", u"0", None))
        self.search_lab.setText(QCoreApplication.translate("main", u"\u641c\u7d22\uff1ax  \u5df2\u52a0\u8f7d\uff1ax/x", None))
        self.sub_search_btn.setText("")
        self.sub_search_btn.setProperty("title", QCoreApplication.translate("main", u"0", None))
        self.playlist_img_btn.setText("")
        self.playlist_img_btn.setProperty("btn", QCoreApplication.translate("main", u"-1", None))
        self.playlist_lab.setText("")
        self.playlist_lab.setProperty("title", QCoreApplication.translate("main", u"0", None))
        self.music_name_display_lab.setText(QCoreApplication.translate("main", u"<b>\u672a\u52a0\u8f7d</b>", None))
        self.music_name_display_lab.setProperty("title", QCoreApplication.translate("main", u"0", None))
        self.progressBar_1.setFormat("")
        self.progressBar_2.setFormat("")
        self.progressBar_3.setFormat("")
        self.progressBar_4.setFormat("")
        self.progressBar_5.setFormat("")
        self.progressBar_6.setFormat("")
        self.progressBar_7.setFormat("")
        self.progressBar_8.setFormat("")
        self.progressBar_9.setFormat("")
        self.progressBar_10.setFormat("")
        self.progressBar_11.setFormat("")
        self.progressBar_12.setFormat("")
        self.progressBar_13.setFormat("")
        self.progressBar_14.setFormat("")
        self.progressBar_15.setFormat("")
        self.progressBar_16.setFormat("")
        self.progressBar_17.setFormat("")
        self.progressBar_18.setFormat("")
        self.progressBar_19.setFormat("")
        self.progressBar_20.setFormat("")
        self.progressBar_21.setFormat("")
        self.progressBar_22.setFormat("")
        self.progressBar_23.setFormat("")
        self.progressBar_24.setFormat("")
        self.progressBar_25.setFormat("")
        self.progressBar_26.setFormat("")
        self.progressBar_27.setFormat("")
        self.progressBar_28.setFormat("")
        self.progressBar_29.setFormat("")
        self.progressBar_30.setFormat("")
        self.progressBar_31.setFormat("")
        self.progressBar_32.setFormat("")
        self.progressBar_33.setFormat("")
        self.progressBar_34.setFormat("")
        self.progressBar_35.setFormat("")
        self.progressBar_36.setFormat("")
        self.progressBar_37.setFormat("")
        self.progressBar_38.setFormat("")
        self.progressBar_39.setFormat("")
        self.progressBar_40.setFormat("")
        self.progressBar_41.setFormat("")
        self.progressBar_42.setFormat("")
        self.progressBar_43.setFormat("")
        self.progressBar_44.setFormat("")
        self.progressBar_45.setFormat("")
        self.progressBar_46.setFormat("")
        self.progressBar_47.setFormat("")
        self.progressBar_48.setFormat("")
        self.progressBar_49.setFormat("")
        self.progressBar_50.setFormat("")
        self.progressBar_51.setFormat("")
        self.progressBar_52.setFormat("")
        self.progressBar_53.setFormat("")
        self.progressBar_54.setFormat("")
        self.progressBar_55.setFormat("")
        self.progressBar_56.setFormat("")
        self.progressBar_57.setFormat("")
        self.progressBar_58.setFormat("")
        self.progressBar_59.setFormat("")
        self.progressBar_60.setFormat("")
        self.progressBar_61.setFormat("")
        self.progressBar_62.setFormat("")
        self.progressBar_63.setFormat("")
        self.progressBar_64.setFormat("")
        self.progressBar_65.setFormat("")
        self.progressBar_66.setFormat("")
        self.progressBar_67.setFormat("")
        self.progressBar_68.setFormat("")
        self.progressBar_69.setFormat("")
        self.progressBar_70.setFormat("")
        self.music_img_btn.setText("")
        self.music_name_lab.setText(QCoreApplication.translate("main", u"\u672a\u52a0\u8f7d\u97f3\u4e50", None))
        self.artist_lab.setText("")
        self.download_btn.setText("")
        self.download_btn.setProperty("play", QCoreApplication.translate("main", u"0", None))
        self.prev_btn.setText("")
        self.prev_btn.setProperty("play", QCoreApplication.translate("main", u"0", None))
        self.play_btn.setText("")
        self.play_btn.setProperty("play", QCoreApplication.translate("main", u"0", None))
        self.next_btn.setText("")
        self.next_btn.setProperty("play", QCoreApplication.translate("main", u"0", None))
        self.repeat_btn.setText("")
        self.repeat_btn.setProperty("play", QCoreApplication.translate("main", u"0", None))
        self.duration_now_lab.setText(QCoreApplication.translate("main", u"00:00", None))
        self.duration_now_lab.setProperty("duration", QCoreApplication.translate("main", u"0", None))
        self.duration_all_lab.setText(QCoreApplication.translate("main", u"00:00", None))
        self.duration_all_lab.setProperty("duration", QCoreApplication.translate("main", u"0", None))
        self.volume_btn.setText("")
        self.volume_btn.setProperty("control", QCoreApplication.translate("main", u"0", None))
        self.mini_btn.setText("")
        self.mini_btn.setProperty("control", QCoreApplication.translate("main", u"0", None))
    # retranslateUi

