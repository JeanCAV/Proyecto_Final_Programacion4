# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'mainwindow.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QLabel, QMainWindow, QMenu,
    QMenuBar, QPushButton, QSizePolicy, QStatusBar,
    QWidget)

class Ui_mainWindow(object):
    def setupUi(self, mainWindow):
        if not mainWindow.objectName():
            mainWindow.setObjectName(u"mainWindow")
        mainWindow.resize(500, 500)
        mainWindow.setMinimumSize(QSize(500, 500))
        mainWindow.setMaximumSize(QSize(500, 500))
        mainWindow.setWindowOpacity(1.000000000000000)
        mainWindow.setStyleSheet(u"QPushButton {\n"
"    background-color: #333333;\n"
"    color: white;\n"
"    border: 2px solid #555555;\n"
"    border-radius: 5px; \n"
"    padding: 10px;\n"
"}\n"
"QPushButton:hover {\n"
" \n"
"    background-color: #555555;\n"
"    border: 2px solid #777777;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #222222;\n"
"}")
        self.centralwidget = QWidget(mainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.centralwidget.setStyleSheet(u"background-color: #282C34;\n"
"")
        self.Title = QLabel(self.centralwidget)
        self.Title.setObjectName(u"Title")
        self.Title.setEnabled(True)
        self.Title.setGeometry(QRect(0, 40, 500, 120))
        font = QFont()
        font.setFamilies([u"Malgun Gothic"])
        font.setPointSize(22)
        font.setBold(True)
        self.Title.setFont(font)
        self.Title.setTextFormat(Qt.TextFormat.AutoText)
        self.Title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.Title.setWordWrap(False)
        self.btnSearchHopital = QPushButton(self.centralwidget)
        self.btnSearchHopital.setObjectName(u"btnSearchHopital")
        self.btnSearchHopital.setGeometry(QRect(150, 220, 200, 55))
        font1 = QFont()
        font1.setFamilies([u"Arial"])
        font1.setPointSize(10)
        font1.setBold(True)
        self.btnSearchHopital.setFont(font1)
        self.btnSearchHopital.setStyleSheet(u"background-color: #46505E;")
        self.btnSearchHopital.setAutoDefault(True)
        self.btnSearchHopital.setFlat(False)
        self.btnsearchDNI = QPushButton(self.centralwidget)
        self.btnsearchDNI.setObjectName(u"btnsearchDNI")
        self.btnsearchDNI.setGeometry(QRect(150, 290, 200, 40))
        self.btnsearchDNI.setFont(font1)
        self.btnsearchDNI.setStyleSheet(u"background-color: #46505E;")
        self.btnadddoctor = QPushButton(self.centralwidget)
        self.btnadddoctor.setObjectName(u"btnadddoctor")
        self.btnadddoctor.setGeometry(QRect(150, 345, 200, 40))
        self.btnadddoctor.setFont(font1)
        self.btnadddoctor.setStyleSheet(u"background-color: #46505E;")
        mainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(mainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 500, 33))
        self.menuSistema_de_Informaci_n_Hospitalaria = QMenu(self.menubar)
        self.menuSistema_de_Informaci_n_Hospitalaria.setObjectName(u"menuSistema_de_Informaci_n_Hospitalaria")
        mainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(mainWindow)
        self.statusbar.setObjectName(u"statusbar")
        mainWindow.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuSistema_de_Informaci_n_Hospitalaria.menuAction())

        self.retranslateUi(mainWindow)

        self.btnSearchHopital.setDefault(True)


        QMetaObject.connectSlotsByName(mainWindow)
    # setupUi

    def retranslateUi(self, mainWindow):
        mainWindow.setWindowTitle(QCoreApplication.translate("mainWindow", u"Sistema de Informacion Hospitalaria", None))
        self.Title.setText(QCoreApplication.translate("mainWindow", u"SISTEMA DE \n"
"INFORMACI\u00d3N\n"
"HOSPITALARIA", None))
        self.btnSearchHopital.setText(QCoreApplication.translate("mainWindow", u"Registrar Hospital \n"
"y Doctores", None))
        self.btnsearchDNI.setText(QCoreApplication.translate("mainWindow", u"Buscar por DNI", None))
        self.btnadddoctor.setText(QCoreApplication.translate("mainWindow", u"Agregar Doctor", None))
        self.menuSistema_de_Informaci_n_Hospitalaria.setTitle("")
    # retranslateUi

