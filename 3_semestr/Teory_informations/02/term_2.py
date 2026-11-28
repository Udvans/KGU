# -*- coding: utf-8 -*-

from PyQt5 import QtCore, QtGui, QtWidgets
import math 

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(1024, 768)
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap("Material/Zv2.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        MainWindow.setWindowIcon(icon)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.Fone = QtWidgets.QLabel(self.centralwidget)
        self.Fone.setGeometry(QtCore.QRect(0, 0, 1920, 1080))
        self.Fone.setText("")
        self.Fone.setPixmap(QtGui.QPixmap("Material/Fone.jpg"))
        self.Fone.setScaledContents(True)
        self.Fone.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignVCenter)
        self.Fone.setObjectName("Fone")
        self.Text_1 = QtWidgets.QLabel(self.centralwidget)
        self.Text_1.setGeometry(QtCore.QRect(10, 20, 700, 50))
        font = QtGui.QFont()
        font.setPointSize(15)
        self.Text_1.setFont(font)
        self.Text_1.setAutoFillBackground(True)
        self.Text_1.setAlignment(QtCore.Qt.AlignCenter)
        self.Text_1.setObjectName("Text_1")
        self.Text_2 = QtWidgets.QLabel(self.centralwidget)
        self.Text_2.setGeometry(QtCore.QRect(10, 150, 700, 50))
        font = QtGui.QFont()
        font.setPointSize(15)
        self.Text_2.setFont(font)
        self.Text_2.setAutoFillBackground(True)
        self.Text_2.setAlignment(QtCore.Qt.AlignCenter)
        self.Text_2.setObjectName("Text_2")
        self.Text_3 = QtWidgets.QLabel(self.centralwidget)
        self.Text_3.setGeometry(QtCore.QRect(10, 280, 700, 50))
        font = QtGui.QFont()
        font.setPointSize(15)
        self.Text_3.setFont(font)
        self.Text_3.setAutoFillBackground(True)
        self.Text_3.setAlignment(QtCore.Qt.AlignCenter)
        self.Text_3.setObjectName("Text_3")
        self.Text_4 = QtWidgets.QLabel(self.centralwidget)
        self.Text_4.setGeometry(QtCore.QRect(10, 410, 700, 50))
        font = QtGui.QFont()
        font.setPointSize(15)
        self.Text_4.setFont(font)
        self.Text_4.setAutoFillBackground(True)
        self.Text_4.setAlignment(QtCore.Qt.AlignCenter)
        self.Text_4.setObjectName("Text_4")
        self.Text_5 = QtWidgets.QLabel(self.centralwidget)
        self.Text_5.setGeometry(QtCore.QRect(10, 570, 700, 50))
        font = QtGui.QFont()
        font.setPointSize(15)
        self.Text_5.setFont(font)
        self.Text_5.setAutoFillBackground(True)
        self.Text_5.setAlignment(QtCore.Qt.AlignCenter)
        self.Text_5.setObjectName("Text_5")
        self.Itog_1 = QtWidgets.QLabel(self.centralwidget)
        self.Itog_1.setGeometry(QtCore.QRect(730, 20, 200, 50))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.Itog_1.setFont(font)
        self.Itog_1.setAutoFillBackground(True)
        self.Itog_1.setText("")
        self.Itog_1.setObjectName("Itog_1")
        self.Itog_2 = QtWidgets.QLabel(self.centralwidget)
        self.Itog_2.setGeometry(QtCore.QRect(730, 150, 200, 50))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.Itog_2.setFont(font)
        self.Itog_2.setAutoFillBackground(True)
        self.Itog_2.setText("")
        self.Itog_2.setObjectName("Itog_2")
        self.Itog_3 = QtWidgets.QLabel(self.centralwidget)
        self.Itog_3.setGeometry(QtCore.QRect(730, 280, 200, 50))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.Itog_3.setFont(font)
        self.Itog_3.setAutoFillBackground(True)
        self.Itog_3.setText("")
        self.Itog_3.setObjectName("Itog_3")
        self.Itog_4 = QtWidgets.QLabel(self.centralwidget)
        self.Itog_4.setGeometry(QtCore.QRect(730, 410, 200, 50))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.Itog_4.setFont(font)
        self.Itog_4.setAutoFillBackground(True)
        self.Itog_4.setText("")
        self.Itog_4.setObjectName("Itog_4")
        self.Itog_5 = QtWidgets.QLabel(self.centralwidget)
        self.Itog_5.setGeometry(QtCore.QRect(730, 570, 200, 50))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.Itog_5.setFont(font)
        self.Itog_5.setAutoFillBackground(True)
        self.Itog_5.setText("")
        self.Itog_5.setObjectName("Itog_5")
        self.Formula_1 = QtWidgets.QLabel(self.centralwidget)
        self.Formula_1.setGeometry(QtCore.QRect(10, 75, 700, 50))
        font = QtGui.QFont()
        font.setPointSize(15)
        self.Formula_1.setFont(font)
        self.Formula_1.setAutoFillBackground(True)
        self.Formula_1.setAlignment(QtCore.Qt.AlignCenter)
        self.Formula_1.setObjectName("Formula_1")
        self.Formula_2 = QtWidgets.QLabel(self.centralwidget)
        self.Formula_2.setGeometry(QtCore.QRect(10, 205, 700, 50))
        font = QtGui.QFont()
        font.setPointSize(15)
        self.Formula_2.setFont(font)
        self.Formula_2.setAutoFillBackground(True)
        self.Formula_2.setAlignment(QtCore.Qt.AlignCenter)
        self.Formula_2.setObjectName("Formula_2")
        self.Formula_3 = QtWidgets.QLabel(self.centralwidget)
        self.Formula_3.setGeometry(QtCore.QRect(10, 335, 700, 50))
        font = QtGui.QFont()
        font.setPointSize(15)
        self.Formula_3.setFont(font)
        self.Formula_3.setAutoFillBackground(True)
        self.Formula_3.setAlignment(QtCore.Qt.AlignCenter)
        self.Formula_3.setObjectName("Formula_3")
        self.Formula_4 = QtWidgets.QLabel(self.centralwidget)
        self.Formula_4.setGeometry(QtCore.QRect(10, 465, 700, 80))
        font = QtGui.QFont()
        font.setPointSize(15)
        self.Formula_4.setFont(font)
        self.Formula_4.setAutoFillBackground(True)
        self.Formula_4.setAlignment(QtCore.Qt.AlignCenter)
        self.Formula_4.setObjectName("Formula_4")
        self.Formula_5 = QtWidgets.QLabel(self.centralwidget)
        self.Formula_5.setGeometry(QtCore.QRect(10, 625, 700, 130))
        font = QtGui.QFont()
        font.setPointSize(15)
        self.Formula_5.setFont(font)
        self.Formula_5.setAutoFillBackground(True)
        self.Formula_5.setAlignment(QtCore.Qt.AlignCenter)
        self.Formula_5.setObjectName("Formula_5")
        self.Calc_button = QtWidgets.QPushButton(self.centralwidget)
        self.Calc_button.setGeometry(QtCore.QRect(730, 630, 200, 60))
        font = QtGui.QFont()
        font.setPointSize(21)
        self.Calc_button.setFont(font)
        self.Calc_button.setObjectName("Calc_button")
        self.exit_button = QtWidgets.QPushButton(self.centralwidget)
        self.exit_button.setGeometry(QtCore.QRect(730, 695, 200, 60))
        font = QtGui.QFont()
        font.setPointSize(21)
        self.exit_button.setFont(font)
        self.exit_button.setText("")
        icon1 = QtGui.QIcon()
        icon1.addPixmap(QtGui.QPixmap("Material/EXIT2.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.exit_button.setIcon(icon1)
        self.exit_button.setIconSize(QtCore.QSize(200, 60))
        self.exit_button.setShortcut("")
        self.exit_button.setCheckable(False)
        self.exit_button.setAutoRepeat(False)
        self.exit_button.setAutoExclusive(False)
        self.exit_button.setObjectName("exit_button")
        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

        self.Kover()

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Виды информации."))
        self.Text_1.setText(_translate("MainWindow", "1. Полная информация l(x) иcточника:"))
        self.Text_2.setText(_translate("MainWindow", "2. Взаимная частная информация l(y2, x2):"))
        self.Text_3.setText(_translate("MainWindow", "3. Условная частная информация l(x2/y2):"))
        self.Text_4.setText(_translate("MainWindow", "4. Среднее количество информации l(y2, X):"))
        self.Text_5.setText(_translate("MainWindow", "5. Среднее количество взаимной информации l(Y,X): "))
        self.Formula_1.setText(_translate("MainWindow", "-P(x1)*Log2(P(x1)) - P(x2)*Log2(P(x2))"))
        self.Formula_2.setText(_translate("MainWindow", "Log2(P(x2, y2)/ (P(x2)* P(y2)))"))
        self.Formula_3.setText(_translate("MainWindow", "Log2(P(x2/ y2)/ P(x2))"))
        self.Formula_4.setText(_translate("MainWindow", "    P(x1, y2)* Log2(P(x1, y2)/ (P(x1)* P(y2)))+ \n"
"  P(x2, y2)* Log2(P(x2, y2)/ (P(x2)* P(y2)))"))
        self.Formula_5.setText(_translate("MainWindow", "  P(x1, y1)* log2(P(x1, y1)/ (P(x1)* P(y1)))+ \n"
"  P(x1, y2)* log2(P(x1, y2)/ (P(x1)* P(y2)))+ \n"
"  P(x2, y1)* log2(P(x2, y1)/ (P(x2)* P(y1)))+ \n"
"P(x2, y2)* log2(P(x2, y2)/ (P(x2)* P(y2)))"))
        self.Calc_button.setText(_translate("MainWindow", "Рассчёт"))


    def Kover(self):
        self.exit_button.clicked.connect(lambda: self.Exit())
        self.Calc_button.clicked.connect(lambda: self.Rasschet())

    def Exit(self):
        quit()

     
    def Rasschet(self):
        # Вариант 3
        px1= 4/5
        px2= 1/5
        py1_x1= 8/9
        py2_x2= 8/9

        # Полная информация I(x) на выходе источника
        I_x= -px1* math.log2(px1)- px2* math.log2(px2)
        self.Itog_1.setText(str(I_x))

        # Расчет условных вероятностей
        py1_x2= 1- py2_x2
        py2_x1= 1- py1_x1

        # Совместные вероятности
        px1y1= px1* py1_x1
        px1y2= px1* py2_x1
        px2y1= px2* py1_x2
        px2y2= px2* py2_x2

        # Безусловные вероятности на выходе
        py1= px1y1+ px2y1
        py2= px1y2+ px2y2

        # Взаимная частная информация I(y2, x2)
        I_y2x2= math.log2(px2y2/ (px2* py2))
        self.Itog_2.setText(str(I_y2x2))

        # Условная частная информация I(x2/y2)
        px2_y2= px2y2/ py2
        I_x2y2= math.log2(px2_y2/ px2)
        self.Itog_3.setText(str(I_x2y2))

        # Среднее количество информации I(y2, X)
        I_y2X= 0
        I_y2X+= px1y2* math.log2(px1y2/ (px1* py2))
        I_y2X+= px2y2* math.log2(px2y2/ (px2* py2))
        self.Itog_4.setText(str(I_y2X))

        # Среднее количество взаимной информации I(Y, X)
        I_XY= 0
        I_XY+= px1y1* math.log2(px1y1/ (px1* py1))
        I_XY+= px1y2* math.log2(px1y2/ (px1* py2))
        I_XY+= px2y1* math.log2(px2y1/ (px2* py1))
        I_XY+= px2y2* math.log2(px2y2/ (px2* py2))
        self.Itog_5.setText(str(I_XY))






if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())
