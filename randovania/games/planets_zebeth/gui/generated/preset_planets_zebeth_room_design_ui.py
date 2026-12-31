# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'preset_planets_zebeth_room_design.ui'
##
## Created by: tools/uic_wrapper.py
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QGroupBox, QLabel,
    QMainWindow, QScrollArea, QSizePolicy, QSpacerItem,
    QVBoxLayout, QWidget)

class Ui_PresetPlanetsZebethRoomDesign(object):
    def setupUi(self, PresetPlanetsZebethRoomDesign):
        if not PresetPlanetsZebethRoomDesign.objectName():
            PresetPlanetsZebethRoomDesign.setObjectName(u"PresetPlanetsZebethRoomDesign")
        PresetPlanetsZebethRoomDesign.resize(770, 660)
        self.root_widget = QWidget(PresetPlanetsZebethRoomDesign)
        self.root_widget.setObjectName(u"root_widget")
        self.root_widget.setMaximumSize(QSize(16777215, 16777215))
        self.verticalLayout = QVBoxLayout(self.root_widget)
        self.verticalLayout.setSpacing(6)
        self.verticalLayout.setContentsMargins(11, 11, 11, 11)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(6, 6, 6, 6)
        self.scroll_area = QScrollArea(self.root_widget)
        self.scroll_area.setObjectName(u"scroll_area")
        self.scroll_area.setWidgetResizable(True)
        self.scroll_contents = QWidget()
        self.scroll_contents.setObjectName(u"scroll_contents")
        self.scroll_layout = QVBoxLayout(self.scroll_contents)
        self.scroll_layout.setSpacing(6)
        self.scroll_layout.setContentsMargins(11, 11, 11, 11)
        self.scroll_layout.setObjectName(u"scroll_layout")
        self.scroll_layout.setContentsMargins(6, 6, 6, 6)
        self.room_group = QGroupBox(self.scroll_contents)
        self.room_group.setObjectName(u"room_group")
        self.unlock_layout = QVBoxLayout(self.room_group)
        self.unlock_layout.setSpacing(6)
        self.unlock_layout.setContentsMargins(11, 11, 11, 11)
        self.unlock_layout.setObjectName(u"unlock_layout")
        self.remove_upper_blocks_morph_tunnel_the_overhang_check = QCheckBox(self.room_group)
        self.remove_upper_blocks_morph_tunnel_the_overhang_check.setObjectName(u"remove_upper_blocks_morph_tunnel_the_overhang_check")

        self.unlock_layout.addWidget(self.remove_upper_blocks_morph_tunnel_the_overhang_check)

        self.remove_upper_blocks_morph_tunnel_the_overhang_label = QLabel(self.room_group)
        self.remove_upper_blocks_morph_tunnel_the_overhang_label.setObjectName(u"remove_upper_blocks_morph_tunnel_the_overhang_label")
        self.remove_upper_blocks_morph_tunnel_the_overhang_label.setWordWrap(True)

        self.unlock_layout.addWidget(self.remove_upper_blocks_morph_tunnel_the_overhang_label)


        self.scroll_layout.addWidget(self.room_group)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.scroll_layout.addItem(self.verticalSpacer)

        self.scroll_area.setWidget(self.scroll_contents)

        self.verticalLayout.addWidget(self.scroll_area)

        PresetPlanetsZebethRoomDesign.setCentralWidget(self.root_widget)

        self.retranslateUi(PresetPlanetsZebethRoomDesign)

        QMetaObject.connectSlotsByName(PresetPlanetsZebethRoomDesign)
    # setupUi

    def retranslateUi(self, PresetPlanetsZebethRoomDesign):
        PresetPlanetsZebethRoomDesign.setWindowTitle(QCoreApplication.translate("PresetPlanetsZebethRoomDesign", u"Other", None))
        self.room_group.setTitle(QCoreApplication.translate("PresetPlanetsZebethRoomDesign", u"Room Design", None))
        self.remove_upper_blocks_morph_tunnel_the_overhang_check.setText(QCoreApplication.translate("PresetPlanetsZebethRoomDesign", u"Remove upper blocks of the morph tunnel in Brinstar - The Overhang", None))
        self.remove_upper_blocks_morph_tunnel_the_overhang_label.setText(QCoreApplication.translate("PresetPlanetsZebethRoomDesign", u"Changes the layout of Brinstar - The Overhang to remove the need to have Morph Ball to cross this room.", None))
    # retranslateUi

