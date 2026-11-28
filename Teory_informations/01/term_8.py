# -*- coding: utf-8 -*-

from PyQt5 import QtCore, QtGui, QtWidgets
import math
import matplotlib.pyplot as plt


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(1024, 768)
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap("Materials/Zv2.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        MainWindow.setWindowIcon(icon)
        MainWindow.setStyleSheet("")
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(0, 0, 1920, 1080))
        font = QtGui.QFont()
        font.setPointSize(56)
        self.label.setFont(font)
        self.label.setText("")
        self.label.setPixmap(QtGui.QPixmap("Materials/fon_1.jpg"))
        self.label.setObjectName("label")
        self.tabWidget = QtWidgets.QTabWidget(self.centralwidget)
        self.tabWidget.setGeometry(QtCore.QRect(16, 19, 1001, 735))
        self.tabWidget.setObjectName("tabWidget")
        self.tab_3 = QtWidgets.QWidget()
        self.tab_3.setObjectName("tab_3")
        self.Fon_1 = QtWidgets.QLabel(self.tab_3)
        self.Fon_1.setGeometry(QtCore.QRect(0, 0, 1024, 748))
        self.Fon_1.setText("")
        self.Fon_1.setTextFormat(QtCore.Qt.AutoText)
        self.Fon_1.setPixmap(QtGui.QPixmap("Materials/Fone.jpg"))
        self.Fon_1.setObjectName("Fon_1")
        self.Text_name = QtWidgets.QLabel(self.tab_3)
        self.Text_name.setGeometry(QtCore.QRect(450, 10, 520, 70))
        font = QtGui.QFont()
        font.setPointSize(21)
        self.Text_name.setFont(font)
        self.Text_name.setAutoFillBackground(True)
        self.Text_name.setAlignment(QtCore.Qt.AlignCenter)
        self.Text_name.setObjectName("Text_name")
        self.Text_result = QtWidgets.QLabel(self.tab_3)
        self.Text_result.setGeometry(QtCore.QRect(450, 90, 301, 70))
        font = QtGui.QFont()
        font.setPointSize(24)
        self.Text_result.setFont(font)
        self.Text_result.setAutoFillBackground(True)
        self.Text_result.setAlignment(QtCore.Qt.AlignCenter)
        self.Text_result.setObjectName("Text_result")
        self.Button_delete = QtWidgets.QPushButton(self.tab_3)
        self.Button_delete.setGeometry(QtCore.QRect(770, 170, 200, 70))
        font = QtGui.QFont()
        font.setPointSize(24)
        self.Button_delete.setFont(font)
        self.Button_delete.setObjectName("Button_delete")
        self.pushButton_3 = QtWidgets.QPushButton(self.tab_3)
        self.pushButton_3.setGeometry(QtCore.QRect(30, 600, 421, 70))
        font = QtGui.QFont()
        font.setPointSize(16)
        self.pushButton_3.setFont(font)
        self.pushButton_3.setObjectName("pushButton_3")
        self.pushButton_6 = QtWidgets.QPushButton(self.tab_3)
        self.pushButton_6.setGeometry(QtCore.QRect(530, 600, 421, 70))
        font = QtGui.QFont()
        font.setPointSize(16)
        self.pushButton_6.setFont(font)
        self.pushButton_6.setObjectName("pushButton_6")
        self.pushButton_5 = QtWidgets.QPushButton(self.tab_3)
        self.pushButton_5.setGeometry(QtCore.QRect(530, 500, 421, 70))
        font = QtGui.QFont()
        font.setPointSize(16)
        self.pushButton_5.setFont(font)
        self.pushButton_5.setObjectName("pushButton_5")
        self.pushButton_2 = QtWidgets.QPushButton(self.tab_3)
        self.pushButton_2.setGeometry(QtCore.QRect(30, 500, 421, 70))
        font = QtGui.QFont()
        font.setPointSize(19)
        self.pushButton_2.setFont(font)
        self.pushButton_2.setObjectName("pushButton_2")
        self.pushButton_1 = QtWidgets.QPushButton(self.tab_3)
        self.pushButton_1.setGeometry(QtCore.QRect(30, 400, 421, 70))
        font = QtGui.QFont()
        font.setPointSize(16)
        self.pushButton_1.setFont(font)
        self.pushButton_1.setObjectName("pushButton_1")
        self.pushButton_4 = QtWidgets.QPushButton(self.tab_3)
        self.pushButton_4.setGeometry(QtCore.QRect(530, 400, 421, 70))
        font = QtGui.QFont()
        font.setPointSize(17)
        self.pushButton_4.setFont(font)
        self.pushButton_4.setObjectName("pushButton_4")
        self.Texter_1 = QtWidgets.QLabel(self.tab_3)
        self.Texter_1.setGeometry(QtCore.QRect(770, 90, 200, 70))
        font = QtGui.QFont()
        font.setPointSize(21)
        self.Texter_1.setFont(font)
        self.Texter_1.setAutoFillBackground(True)
        self.Texter_1.setText("")
        self.Texter_1.setObjectName("Texter_1")
        self.tabWidget.addTab(self.tab_3, "")
        self.tab_2 = QtWidgets.QWidget()
        self.tab_2.setObjectName("tab_2")
        self.Fon_2 = QtWidgets.QLabel(self.tab_2)
        self.Fon_2.setGeometry(QtCore.QRect(0, 0, 1024, 748))
        self.Fon_2.setText("")
        self.Fon_2.setPixmap(QtGui.QPixmap("Materials/Fone.jpg"))
        self.Fon_2.setObjectName("Fon_2")
        self.Text_variant = QtWidgets.QLabel(self.tab_2)
        self.Text_variant.setGeometry(QtCore.QRect(480, 10, 500, 70))
        font = QtGui.QFont()
        font.setPointSize(21)
        self.Text_variant.setFont(font)
        self.Text_variant.setAutoFillBackground(True)
        self.Text_variant.setAlignment(QtCore.Qt.AlignCenter)
        self.Text_variant.setObjectName("Text_variant")
        self.Formules = QtWidgets.QLabel(self.tab_2)
        self.Formules.setGeometry(QtCore.QRect(10, 10, 450, 70))
        self.Formules.setText("")
        self.Formules.setPixmap(QtGui.QPixmap("Materials/Screenshot_1.png"))
        self.Formules.setScaledContents(True)
        self.Formules.setObjectName("Formules")
        self.Button_Rasschet_2 = QtWidgets.QPushButton(self.tab_2)
        self.Button_Rasschet_2.setGeometry(QtCore.QRect(780, 620, 200, 75))
        font = QtGui.QFont()
        font.setPointSize(24)
        self.Button_Rasschet_2.setFont(font)
        self.Button_Rasschet_2.setObjectName("Button_Rasschet_2")
        self.Button_delete_2 = QtWidgets.QPushButton(self.tab_2)
        self.Button_delete_2.setGeometry(QtCore.QRect(570, 620, 200, 75))
        font = QtGui.QFont()
        font.setPointSize(24)
        self.Button_delete_2.setFont(font)
        self.Button_delete_2.setObjectName("Button_delete_2")
        self.Tableses = QtWidgets.QLabel(self.tab_2)
        self.Tableses.setGeometry(QtCore.QRect(529, 160, 451, 371))
        font = QtGui.QFont()
        font.setPointSize(12)
        self.Tableses.setFont(font)
        self.Tableses.setAutoFillBackground(True)
        self.Tableses.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.Tableses.setObjectName("Tableses")
        self.label_Graf = QtWidgets.QLabel(self.tab_2)
        self.label_Graf.setGeometry(QtCore.QRect(10, 160, 491, 371))
        self.label_Graf.setText("")
        self.label_Graf.setPixmap(QtGui.QPixmap("Materials/noimages.jpg"))
        self.label_Graf.setScaledContents(True)
        self.label_Graf.setObjectName("label_Graf")
        self.tabWidget.addTab(self.tab_2, "")
        self.tab_4 = QtWidgets.QWidget()
        self.tab_4.setObjectName("tab_4")
        self.Fon_3 = QtWidgets.QLabel(self.tab_4)
        self.Fon_3.setGeometry(QtCore.QRect(0, 0, 1024, 748))
        self.Fon_3.setText("")
        self.Fon_3.setPixmap(QtGui.QPixmap("Materials/Fone.jpg"))
        self.Fon_3.setObjectName("Fon_3")
        self.Text_varior = QtWidgets.QLabel(self.tab_4)
        self.Text_varior.setGeometry(QtCore.QRect(455, 10, 510, 70))
        font = QtGui.QFont()
        font.setPointSize(21)
        self.Text_varior.setFont(font)
        self.Text_varior.setAutoFillBackground(True)
        self.Text_varior.setAlignment(QtCore.Qt.AlignCenter)
        self.Text_varior.setObjectName("Text_varior")
        self.Kartinka = QtWidgets.QLabel(self.tab_4)
        self.Kartinka.setGeometry(QtCore.QRect(30, 10, 400, 280))
        self.Kartinka.setText("")
        self.Kartinka.setPixmap(QtGui.QPixmap("Materials/Screenshot_3.png"))
        self.Kartinka.setScaledContents(True)
        self.Kartinka.setObjectName("Kartinka")
        self.formules_2 = QtWidgets.QLabel(self.tab_4)
        self.formules_2.setGeometry(QtCore.QRect(30, 340, 400, 81))
        self.formules_2.setText("")
        self.formules_2.setPixmap(QtGui.QPixmap("Materials/Screenshot_2.png"))
        self.formules_2.setScaledContents(True)
        self.formules_2.setObjectName("formules_2")
        self.textBrowser = QtWidgets.QTextBrowser(self.tab_4)
        self.textBrowser.setGeometry(QtCore.QRect(30, 480, 400, 161))
        font = QtGui.QFont()
        font.setPointSize(8)
        self.textBrowser.setFont(font)
        self.textBrowser.setObjectName("textBrowser")
        self.label_7 = QtWidgets.QLabel(self.tab_4)
        self.label_7.setGeometry(QtCore.QRect(455, 290, 510, 171))
        self.label_7.setText("")
        self.label_7.setPixmap(QtGui.QPixmap("Materials/Screenshot_4.png"))
        self.label_7.setScaledContents(True)
        self.label_7.setObjectName("label_7")
        self.Celes_1 = QtWidgets.QLabel(self.tab_4)
        self.Celes_1.setGeometry(QtCore.QRect(455, 480, 400, 70))
        font = QtGui.QFont()
        font.setPointSize(21)
        self.Celes_1.setFont(font)
        self.Celes_1.setAutoFillBackground(True)
        self.Celes_1.setAlignment(QtCore.Qt.AlignCenter)
        self.Celes_1.setObjectName("Celes_1")
        self.Celes_2 = QtWidgets.QLabel(self.tab_4)
        self.Celes_2.setGeometry(QtCore.QRect(455, 570, 400, 70))
        font = QtGui.QFont()
        font.setPointSize(21)
        self.Celes_2.setFont(font)
        self.Celes_2.setAutoFillBackground(True)
        self.Celes_2.setAlignment(QtCore.Qt.AlignCenter)
        self.Celes_2.setObjectName("Celes_2")
        self.Button__delete_3 = QtWidgets.QPushButton(self.tab_4)
        self.Button__delete_3.setGeometry(QtCore.QRect(765, 100, 200, 75))
        font = QtGui.QFont()
        font.setPointSize(24)
        self.Button__delete_3.setFont(font)
        self.Button__delete_3.setObjectName("Button__delete_3")
        self.Button_rasschet_3 = QtWidgets.QPushButton(self.tab_4)
        self.Button_rasschet_3.setGeometry(QtCore.QRect(765, 190, 200, 75))
        font = QtGui.QFont()
        font.setPointSize(25)
        self.Button_rasschet_3.setFont(font)
        self.Button_rasschet_3.setObjectName("Button_rasschet_3")
        self.Texter_C_1 = QtWidgets.QLabel(self.tab_4)
        self.Texter_C_1.setGeometry(QtCore.QRect(870, 480, 95, 70))
        font = QtGui.QFont()
        font.setPointSize(21)
        self.Texter_C_1.setFont(font)
        self.Texter_C_1.setAutoFillBackground(True)
        self.Texter_C_1.setText("")
        self.Texter_C_1.setObjectName("Texter_C_1")
        self.Texter_C_2 = QtWidgets.QLabel(self.tab_4)
        self.Texter_C_2.setGeometry(QtCore.QRect(870, 570, 95, 70))
        font = QtGui.QFont()
        font.setPointSize(21)
        self.Texter_C_2.setFont(font)
        self.Texter_C_2.setAutoFillBackground(True)
        self.Texter_C_2.setText("")
        self.Texter_C_2.setObjectName("Texter_C_2")
        self.tabWidget.addTab(self.tab_4, "")
        self.tab_5 = QtWidgets.QWidget()
        self.tab_5.setObjectName("tab_5")
        self.label_5 = QtWidgets.QLabel(self.tab_5)
        self.label_5.setGeometry(QtCore.QRect(0, 0, 1024, 748))
        self.label_5.setText("")
        self.label_5.setPixmap(QtGui.QPixmap("Materials/Fone.jpg"))
        self.label_5.setObjectName("label_5")
        self.formules_4 = QtWidgets.QLabel(self.tab_5)
        self.formules_4.setGeometry(QtCore.QRect(36, 32, 501, 651))
        self.formules_4.setText("")
        self.formules_4.setPixmap(QtGui.QPixmap("Materials/Screenshot_5.png"))
        self.formules_4.setScaledContents(True)
        self.formules_4.setObjectName("formules_4")
        self.tabWidget.addTab(self.tab_5, "")
        self.tab_6 = QtWidgets.QWidget()
        self.tab_6.setObjectName("tab_6")
        self.label_6 = QtWidgets.QLabel(self.tab_6)
        self.label_6.setGeometry(QtCore.QRect(0, 0, 1024, 748))
        self.label_6.setText("")
        self.label_6.setPixmap(QtGui.QPixmap("Materials/Fone.jpg"))
        self.label_6.setObjectName("label_6")
        self.Exit_button = QtWidgets.QPushButton(self.tab_6)
        self.Exit_button.setGeometry(QtCore.QRect(480, 250, 475, 230))
        self.Exit_button.setText("")
        icon1 = QtGui.QIcon()
        icon1.addPixmap(QtGui.QPixmap("Materials/exit.jpg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.Exit_button.setIcon(icon1)
        self.Exit_button.setIconSize(QtCore.QSize(477, 349))
        self.Exit_button.setObjectName("Exit_button")
        self.tabWidget.addTab(self.tab_6, "")
        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)
        self.tabWidget.setCurrentIndex(0)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

        
        self.Forget()

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Количество информации."))
        self.Text_name.setText(_translate("MainWindow", "Пономарев Андрей Вариант 17"))
        self.Text_result.setText(_translate("MainWindow", "Результат"))
        self.Button_delete.setText(_translate("MainWindow", "Очистить"))
        self.pushButton_3.setText(_translate("MainWindow", "Размещение из h элементов по I"))
        self.pushButton_6.setText(_translate("MainWindow", "Перестановки с повторениями"))
        self.pushButton_5.setText(_translate("MainWindow", "Перестановки из h элементов"))
        self.pushButton_2.setText(_translate("MainWindow", "Сочетания с повторениями"))
        self.pushButton_1.setText(_translate("MainWindow", "Сочетания из h элементов по I"))
        self.pushButton_4.setText(_translate("MainWindow", "Размещение с повторениями"))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_3), _translate("MainWindow", "Комбинаторные методы."))
        self.Text_variant.setText(_translate("MainWindow", "Пономарев Андрей Вариант 17"))
        self.Button_Rasschet_2.setText(_translate("MainWindow", "Рассчёт"))
        self.Button_delete_2.setText(_translate("MainWindow", "Очистить"))
        self.Tableses.setText(_translate("MainWindow", "//"))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_2), _translate("MainWindow", "Метод Шеннона."))
        self.Text_varior.setText(_translate("MainWindow", "Пономарев Андрей Вариант 17"))
        self.textBrowser.setHtml(_translate("MainWindow", "<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"</style></head><body style=\" font-family:\'MS Shell Dlg 2\'; font-size:8pt; font-weight:400; font-style:normal;\">\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:14pt;\">I целес. &gt;0- информация полезная</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-size:12pt;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:14pt;\">I целес. =0- информация пустая</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-size:12pt;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:14pt;\">I целес. &lt;0- дезинформация</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-size:12pt;\"><br /></p></body></html>"))
        self.Celes_1.setText(_translate("MainWindow", "I целесообразности 1"))
        self.Celes_2.setText(_translate("MainWindow", "I целесообразности 2"))
        self.Button__delete_3.setText(_translate("MainWindow", "Очистить"))
        self.Button_rasschet_3.setText(_translate("MainWindow", "Рассчёт"))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_4), _translate("MainWindow", "Мера Харкевича."))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_5), _translate("MainWindow", "Формулы."))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_6), _translate("MainWindow", "Выход"))



    def Forget(self):
        self.Exit_button.clicked.connect(lambda: self.Exit())
        self.pushButton_1.clicked.connect(lambda: self.Rasschet_1())
        self.pushButton_2.clicked.connect(lambda: self.Rasschet_2())
        self.pushButton_3.clicked.connect(lambda: self.Rasschet_3())
        self.pushButton_4.clicked.connect(lambda: self.Rasschet_4())
        self.pushButton_5.clicked.connect(lambda: self.Rasschet_5())
        self.pushButton_6.clicked.connect(lambda: self.Rasschet_6())
        self.Button_delete.clicked.connect(lambda: self.Delete_1())
        self.Button_Rasschet_2.clicked.connect(lambda: self.Grafik())
        self.Button_delete_2.clicked.connect(lambda: self.Master())
        self.Button_rasschet_3.clicked.connect(lambda: self.Obraz())
        self.Button__delete_3.clicked.connect(lambda: self.Pool())

    N= 17
    h= N+2
    i= 2
    alpfa= 2
    beta= 2
    font_3 = QtGui.QFont()
    font_3.setPointSize(21)
    
        
    def Exit(self):
        quit()


    def Rasschet_1(self):
        self.Texter_1.setFont(self.font_3)
        self.Itog= math.factorial(self.h)/(math.factorial(self.i)*(math.factorial(self.h- self.i)))
        self.Texter_1.setText(str(self.Itog))

    def Rasschet_2(self):
        self.Texter_1.setFont(self.font_3)
        self.Itog= math.factorial(self.h + self.i -1)/(math.factorial(self.i)*(math.factorial(self.h- self.i)))
        self.Texter_1.setText(str(self.Itog))

    def Rasschet_3(self):
        self.Texter_1.setFont(self.font_3)
        self.Itog= math.factorial(self.h)/(math.factorial(self.h- self.i))
        self.Texter_1.setText(str(self.Itog))

    def Rasschet_4(self):
        self.Texter_1.setFont(self.font_3)
        self.Itog= self.h** self.i
        self.Texter_1.setText(str(self.Itog))

    def Rasschet_5(self):
        self.Texter_1.setFont(self.font_3)
        self.Itog= math.factorial(round(self.N/2))
        self.Texter_1.setText(str(self.Itog))

    def Rasschet_6(self):
        self.Itog= (self.alpfa+ self.beta+ self.N)/math.factorial(self.alpfa)* math.factorial(self.beta)* math.factorial(self.N)
        self.font_2 = QtGui.QFont()
        self.font_2.setPointSize(14)
        self.Texter_1.setFont(self.font_2)
        self.Texter_1.setText(str(self.Itog))

    def Delete_1(self):
        self.Texter_1.setText("")


    def Grafik(self):
        self.x_pos= [0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45, 0.50, 0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.85, 0.90]
        self.y_pos= []

        self.p3= round(1/(self.N+1),4)
        self.p2= 0.05
        self.Iter= 1
        self.Iteracia= "Итерация  /     p1   /   p2   /     p3   /   H \n"

        while (self.p2 <= 0.95):

            self.p1= 1- self.p2- self.p3
            self.HH= -(self.p1* math.log2(self.p1)+ self.p2* math.log2(self.p2)+ self.p3* math.log2(self.p3))
            self.y_pos.append(self.HH)
            if (self.Iter<10) and (self.Iter % 2 == 0):
                self.Iteracia+= str(self.Iter)+ "              /  "+str(round(self.p1, 3))+"  / "+str(round(self.p2, 2))+"   /  "+str(round(self.p3, 3))+"  / "+str(round(self.HH, 3))+ "\n"
            elif (self.Iter<10):
                self.Iteracia+= str(self.Iter)+ "              /  "+str(round(self.p1, 3))+"  / "+str(round(self.p2, 2))+" /  "+str(round(self.p3, 3))+"  / "+str(round(self.HH, 3))+ "\n"
            elif (self.Iter % 2 == 0):
                self.Iteracia+= str(self.Iter)+ "            /  "+str(round(self.p1, 3))+"  / "+str(round(self.p2, 2))+"   /  "+str(round(self.p3, 3))+"  / "+str(round(self.HH, 3))+ "\n"
            else:
                self.Iteracia+= str(self.Iter)+ "            /  "+str(round(self.p1, 3))+"  / "+str(round(self.p2, 3))+" /  "+str(round(self.p3, 3))+"  / "+str(round(self.HH, 3))+ "\n"
            self.p2+= 0.05
            self.Iter+=1

        print(self.Iteracia)
        #print(self.y_pos)
        self.Tableses.setText(self.Iteracia)

        Delpfin(self.x_pos, self.y_pos)
        self.label_Graf.setPixmap(QtGui.QPixmap("graf.png"))


    def Master(self):
        self.Tableses.setText("//")
        self.label_Graf.setPixmap(QtGui.QPixmap("materials/noimages.jpg"))

    def Obraz(self):
        self.Bobr_1= round((math.log2((3/self.N)*(2/self.N))* math.log2(1/3)), 4)
        self.Bobr_2= round((math.log2(2/self.N)* math.log2(1/3)), 4)

        self.Texter_C_1.setText(str(self.Bobr_1))
        self.Texter_C_2.setText(str(self.Bobr_2))

    def Pool(self):
        self.Texter_C_1.setText("")
        self.Texter_C_2.setText("")


def Delpfin(x, y):
    plt.plot(x, y) 
    plt.grid(True)
    plt.savefig("graf.png")
    


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())
