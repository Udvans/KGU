 # -*- coding: utf-8 -*-

from PyQt5 import QtCore, QtGui, QtWidgets
import math 
import matplotlib
import matplotlib.pyplot as plt
import numpy as np
from PyQt5.QtWidgets import QMessageBox

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(1024, 768)
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap("Material/Zv2.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        MainWindow.setWindowIcon(icon)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(0, 0, 1920, 1080))
        font = QtGui.QFont()
        font.setPointSize(27)
        self.label.setFont(font)
        self.label.setAutoFillBackground(False)
        self.label.setStyleSheet("background-color: rgb(0, 0, 0);\n"
"color: rgb(52, 255, 86);")
        self.label.setText("")
        self.label.setPixmap(QtGui.QPixmap("Material/Fon.jpg"))
        self.label.setScaledContents(True)
        self.label.setObjectName("label")
        self.tabWidget = QtWidgets.QTabWidget(self.centralwidget)
        self.tabWidget.setGeometry(QtCore.QRect(10, 10, 1000, 745))
        self.tabWidget.setObjectName("tabWidget")
        self.tab = QtWidgets.QWidget()
        self.tab.setObjectName("tab")
        self.fone = QtWidgets.QLabel(self.tab)
        self.fone.setGeometry(QtCore.QRect(0, 0, 1000, 800))
        self.fone.setText("")
        self.fone.setPixmap(QtGui.QPixmap("Material/Fone.jpg"))
        self.fone.setObjectName("fone")
        self.label_7 = QtWidgets.QLabel(self.tab)
        self.label_7.setGeometry(QtCore.QRect(10, 5, 975, 45))
        self.label_7.setAutoFillBackground(True)
        self.label_7.setAlignment(QtCore.Qt.AlignCenter)
        self.label_7.setObjectName("label_7")
        self.label_Um1 = QtWidgets.QLabel(self.tab)
        self.label_Um1.setGeometry(QtCore.QRect(10, 65, 140, 40))
        self.label_Um1.setAutoFillBackground(True)
        self.label_Um1.setAlignment(QtCore.Qt.AlignCenter)
        self.label_Um1.setObjectName("label_Um1")
        self.label_Um2 = QtWidgets.QLabel(self.tab)
        self.label_Um2.setGeometry(QtCore.QRect(10, 115, 140, 40))
        self.label_Um2.setAutoFillBackground(True)
        self.label_Um2.setAlignment(QtCore.Qt.AlignCenter)
        self.label_Um2.setObjectName("label_Um2")
        self.label_F1 = QtWidgets.QLabel(self.tab)
        self.label_F1.setGeometry(QtCore.QRect(10, 165, 140, 40))
        self.label_F1.setAutoFillBackground(True)
        self.label_F1.setAlignment(QtCore.Qt.AlignCenter)
        self.label_F1.setObjectName("label_F1")
        self.label_F2 = QtWidgets.QLabel(self.tab)
        self.label_F2.setGeometry(QtCore.QRect(10, 215, 140, 40))
        self.label_F2.setAutoFillBackground(True)
        self.label_F2.setAlignment(QtCore.Qt.AlignCenter)
        self.label_F2.setObjectName("label_F2")
        self.label_ghastota = QtWidgets.QLabel(self.tab)
        self.label_ghastota.setGeometry(QtCore.QRect(10, 365, 140, 40))
        self.label_ghastota.setAutoFillBackground(True)
        self.label_ghastota.setAlignment(QtCore.Qt.AlignCenter)
        self.label_ghastota.setObjectName("label_ghastota")
        self.label_13 = QtWidgets.QLabel(self.tab)
        self.label_13.setGeometry(QtCore.QRect(10, 265, 140, 40))
        self.label_13.setAutoFillBackground(True)
        self.label_13.setText("")
        self.label_13.setPixmap(QtGui.QPixmap("Material/Screenshot_2.png"))
        self.label_13.setScaledContents(True)
        self.label_13.setAlignment(QtCore.Qt.AlignCenter)
        self.label_13.setObjectName("label_13")
        self.label_14 = QtWidgets.QLabel(self.tab)
        self.label_14.setGeometry(QtCore.QRect(10, 315, 140, 40))
        self.label_14.setAutoFillBackground(True)
        self.label_14.setText("")
        self.label_14.setPixmap(QtGui.QPixmap("Material/Screenshot_3.png"))
        self.label_14.setScaledContents(True)
        self.label_14.setAlignment(QtCore.Qt.AlignCenter)
        self.label_14.setObjectName("label_14")
        self.textEdit = QtWidgets.QTextEdit(self.tab)
        self.textEdit.setGeometry(QtCore.QRect(155, 65, 100, 40))
        font = QtGui.QFont()
        font.setPointSize(13)
        self.textEdit.setFont(font)
        self.textEdit.setObjectName("textEdit")
        self.textEdit_2 = QtWidgets.QTextEdit(self.tab)
        self.textEdit_2.setGeometry(QtCore.QRect(155, 115, 100, 40))
        font = QtGui.QFont()
        font.setPointSize(13)
        self.textEdit_2.setFont(font)
        self.textEdit_2.setObjectName("textEdit_2")
        self.textEdit_3 = QtWidgets.QTextEdit(self.tab)
        self.textEdit_3.setGeometry(QtCore.QRect(155, 265, 100, 40))
        font = QtGui.QFont()
        font.setPointSize(13)
        self.textEdit_3.setFont(font)
        self.textEdit_3.setObjectName("textEdit_3")
        self.textEdit_4 = QtWidgets.QTextEdit(self.tab)
        self.textEdit_4.setGeometry(QtCore.QRect(155, 315, 100, 40))
        font = QtGui.QFont()
        font.setPointSize(13)
        self.textEdit_4.setFont(font)
        self.textEdit_4.setObjectName("textEdit_4")
        self.textEdit_5 = QtWidgets.QTextEdit(self.tab)
        self.textEdit_5.setGeometry(QtCore.QRect(155, 165, 100, 40))
        font = QtGui.QFont()
        font.setPointSize(13)
        self.textEdit_5.setFont(font)
        self.textEdit_5.setObjectName("textEdit_5")
        self.textEdit_6 = QtWidgets.QTextEdit(self.tab)
        self.textEdit_6.setGeometry(QtCore.QRect(155, 215, 100, 40))
        font = QtGui.QFont()
        font.setPointSize(13)
        self.textEdit_6.setFont(font)
        self.textEdit_6.setObjectName("textEdit_6")
        self.textEdit_7 = QtWidgets.QTextEdit(self.tab)
        self.textEdit_7.setGeometry(QtCore.QRect(155, 365, 100, 40))
        font = QtGui.QFont()
        font.setPointSize(13)
        self.textEdit_7.setFont(font)
        self.textEdit_7.setObjectName("textEdit_7")
        self.Rass_Button = QtWidgets.QPushButton(self.tab)
        self.Rass_Button.setGeometry(QtCore.QRect(10, 460, 245, 50))
        font = QtGui.QFont()
        font.setPointSize(13)
        self.Rass_Button.setFont(font)
        self.Rass_Button.setObjectName("Rass_Button")
        self.Graf_Button = QtWidgets.QPushButton(self.tab)
        self.Graf_Button.setGeometry(QtCore.QRect(10, 515, 245, 50))
        font = QtGui.QFont()
        font.setPointSize(12)
        self.Graf_Button.setFont(font)
        self.Graf_Button.setObjectName("Graf_Button")
        self.Exit_Button = QtWidgets.QPushButton(self.tab)
        self.Exit_Button.setGeometry(QtCore.QRect(10, 575, 245, 130))
        font = QtGui.QFont()
        font.setPointSize(12)
        self.Exit_Button.setFont(font)
        self.Exit_Button.setText("")
        icon1 = QtGui.QIcon()
        icon1.addPixmap(QtGui.QPixmap("Material/exit.jpg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.Exit_Button.setIcon(icon1)
        self.Exit_Button.setIconSize(QtCore.QSize(250, 200))
        self.Exit_Button.setObjectName("Exit_Button")
        self.textBrowser = QtWidgets.QTextBrowser(self.tab)
        self.textBrowser.setGeometry(QtCore.QRect(435, 65, 550, 310))
        font = QtGui.QFont()
        font.setPointSize(11)
        self.textBrowser.setFont(font)
        self.textBrowser.setObjectName("textBrowser")
        self.label_8 = QtWidgets.QLabel(self.tab)
        self.label_8.setGeometry(QtCore.QRect(435, 390, 550, 310))
        self.label_8.setText("")
        self.label_8.setPixmap(QtGui.QPixmap("Material/noimages.jpg"))
        self.label_8.setScaledContents(True)
        self.label_8.setObjectName("label_8")
        self.tabWidget.addTab(self.tab, "")
        self.tab_2 = QtWidgets.QWidget()
        self.tab_2.setObjectName("tab_2")
        self.fone2 = QtWidgets.QLabel(self.tab_2)
        self.fone2.setGeometry(QtCore.QRect(0, 0, 1000, 800))
        self.fone2.setText("")
        self.fone2.setPixmap(QtGui.QPixmap("Material/Fone.jpg"))
        self.fone2.setObjectName("fone2")
        self.label_4 = QtWidgets.QLabel(self.tab_2)
        self.label_4.setGeometry(QtCore.QRect(426, 10, 531, 361))
        self.label_4.setText("")
        self.label_4.setPixmap(QtGui.QPixmap("Material/Screenshot_1.png"))
        self.label_4.setScaledContents(True)
        self.label_4.setObjectName("label_4")
        self.label_2 = QtWidgets.QLabel(self.tab_2)
        self.label_2.setGeometry(QtCore.QRect(10, 10, 320, 35))
        font = QtGui.QFont()
        font.setPointSize(9)
        self.label_2.setFont(font)
        self.label_2.setAutoFillBackground(True)
        self.label_2.setAlignment(QtCore.Qt.AlignCenter)
        self.label_2.setObjectName("label_2")
        self.label_3 = QtWidgets.QLabel(self.tab_2)
        self.label_3.setGeometry(QtCore.QRect(10, 60, 320, 41))
        self.label_3.setText("")
        self.label_3.setPixmap(QtGui.QPixmap("Material/Screenshot_4.png"))
        self.label_3.setScaledContents(True)
        self.label_3.setObjectName("label_3")
        self.label_5 = QtWidgets.QLabel(self.tab_2)
        self.label_5.setGeometry(QtCore.QRect(10, 110, 320, 121))
        self.label_5.setText("")
        self.label_5.setPixmap(QtGui.QPixmap("Material/Screenshot_5.png"))
        self.label_5.setScaledContents(True)
        self.label_5.setObjectName("label_5")
        self.label_6 = QtWidgets.QLabel(self.tab_2)
        self.label_6.setGeometry(QtCore.QRect(10, 250, 320, 335))
        font = QtGui.QFont()
        font.setPointSize(10)
        self.label_6.setFont(font)
        self.label_6.setAutoFillBackground(True)
        self.label_6.setTextFormat(QtCore.Qt.AutoText)
        self.label_6.setAlignment(QtCore.Qt.AlignCenter)
        self.label_6.setObjectName("label_6")
        self.tabWidget.addTab(self.tab_2, "")
        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)
        self.tabWidget.setCurrentIndex(0)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

        self.Gol()

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Дискретное преобразование сигналов"))
        self.label_7.setText(_translate("MainWindow", "Для дискретизации аналогового сигнала без потери информации частота отсчетов должна быть как минимум в два раза выше верхней граничной частоты спектра сигнала. "))
        self.label_Um1.setText(_translate("MainWindow", "Um1, B:"))
        self.label_Um2.setText(_translate("MainWindow", "Um2, B:"))
        self.label_F1.setText(_translate("MainWindow", "F1, кГц:"))
        self.label_F2.setText(_translate("MainWindow", "F2, кГц:"))
        self.label_ghastota.setText(_translate("MainWindow", "Частота дискр. (кГц):"))
        self.textEdit.setHtml(_translate("MainWindow", "<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"</style></head><body style=\" font-family:\'MS Shell Dlg 2\'; font-size:13pt; font-weight:400; font-style:normal;\">\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\">10</p></body></html>"))
        self.textEdit_2.setHtml(_translate("MainWindow", "<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"</style></head><body style=\" font-family:\'MS Shell Dlg 2\'; font-size:13pt; font-weight:400; font-style:normal;\">\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\">7</p></body></html>"))
        self.textEdit_3.setHtml(_translate("MainWindow", "<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"</style></head><body style=\" font-family:\'MS Shell Dlg 2\'; font-size:13pt; font-weight:400; font-style:normal;\">\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\">70</p></body></html>"))
        self.textEdit_4.setHtml(_translate("MainWindow", "<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"</style></head><body style=\" font-family:\'MS Shell Dlg 2\'; font-size:13pt; font-weight:400; font-style:normal;\">\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\">50</p></body></html>"))
        self.textEdit_5.setHtml(_translate("MainWindow", "<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"</style></head><body style=\" font-family:\'MS Shell Dlg 2\'; font-size:13pt; font-weight:400; font-style:normal;\">\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\">10</p></body></html>"))
        self.textEdit_6.setHtml(_translate("MainWindow", "<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"</style></head><body style=\" font-family:\'MS Shell Dlg 2\'; font-size:13pt; font-weight:400; font-style:normal;\">\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\">5</p></body></html>"))
        self.textEdit_7.setHtml(_translate("MainWindow", "<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"</style></head><body style=\" font-family:\'MS Shell Dlg 2\'; font-size:13pt; font-weight:400; font-style:normal;\">\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\">50</p></body></html>"))
        self.Rass_Button.setText(_translate("MainWindow", "Рассчёт"))
        self.Graf_Button.setText(_translate("MainWindow", "Построить график"))
        self.textBrowser.setHtml(_translate("MainWindow", "<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"</style></head><body style=\" font-family:\'MS Shell Dlg 2\'; font-size:10pt; font-weight:400; font-style:normal;\">\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:8.25pt;\">//</span></p></body></html>"))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab), _translate("MainWindow", "Рассчёты"))
        self.label_2.setText(_translate("MainWindow", "Аналоговый сигнал:"))
        self.label_6.setText(_translate("MainWindow", "Две формы представления информации:\n"
"– непрерывная (аналоговая);\n"
"– прерывистая (цифровая, дискретная).\n"
"Непрерывная форма характеризует \n"
"процесс, не имеющий перерывов\n"
"и изменяющийся в любой момент \n"
"времени и на любую величину.\n"
"Цифровой сигнал изменяется в \n"
"определённые моменты времени и\n"
"принимает заранее обусловленные\n"
" значения.\n"
"Для преобразования аналогового сигнала \n"
"в цифровой необходимо\n"
"провести дискретизацию непрерывного\n"
" сигнала во времени, квантование\n"
"по уровню и кодирование\n"
" отобранных значений. "))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_2), _translate("MainWindow", "Формулы"))

    Rass_tf= False
    def Gol(self):
        self.Rass_Button.clicked.connect(lambda: self.Rasschet())
        self.Exit_Button.clicked.connect(lambda: self.Vihod())
        self.Graf_Button.clicked.connect(lambda: self.Grafik())

    def Rasschet(self):
        try:
            self.Rass_tf= True

            Um1= self.textEdit.toPlainText()
            Um2= self.textEdit_2.toPlainText()
            F1= self.textEdit_5.toPlainText()
            F2= self.textEdit_6.toPlainText()
            phi01= self.textEdit_3.toPlainText()
            phi02= self.textEdit_4.toPlainText()
            sam= self.textEdit_7.toPlainText()


            Max= max(int(F1), int(F2))
            Min= 2* Max
            
            result= "Результаты рассчётов: \n"
            result+=("Максимальная частота: "+ str(Max)+ "кГц. \n")
            result+=("Минимальная частота дискретизации по Котельникову: "+ str(Min)+ "кГц. \n")

            if (int(str(sam))> Min):
                result+=("Условие теоремы Котельникова выполнено. \n")
                result+=("Сигнал может быть восстановлен без искажения.")
            else:
                result+=("Условие теоремы Котельникова не выполнено. \n")
                result+=("Восстановление сигнала будет с искажением.")

            self.textBrowser.setText(result)

            print(Um1, Um2, F1, F2, phi01, phi02, sam)

        except:
            error= QMessageBox()
            error.setWindowTitle("Ошибка")
            error.setText("Что-то пошло не так.")
            error.setIcon(QMessageBox.Warning)
            error.setStandardButtons(QMessageBox.Ok)
            error.exec_()

    def Grafik(self):
        if (self.Rass_tf == False):
            error= QMessageBox()
            error.setWindowTitle("Ошибка")
            error.setText("Для построения графика требуется произвести рассчёты.")
            error.setIcon(QMessageBox.Warning)
            error.setStandardButtons(QMessageBox.Ok)
            error.exec_()
        else:
            self.Graf_rass()

    def Graf_rass(self):
        Analog_L= []
        Diskret_L=[]
        Signal_L=[]
        Time_L= []
        Time_SL= []
        Um1= int(self.textEdit.toPlainText())
        Um2= int(self.textEdit_2.toPlainText())
        F1= int(self.textEdit_5.toPlainText())
        F2= int(self.textEdit_6.toPlainText())
        phi01= int(self.textEdit_3.toPlainText())
        phi02= int(self.textEdit_4.toPlainText())
        sam= int(self.textEdit_7.toPlainText())
        
        
        def Analog(t):
            w1= 2* math.pi* F1* 1000
            w2= 2* math.pi* F2* 1000

            fir1= phi01* math.pi/ 180
            fir2= phi02* math.pi/ 180

            result= Um1* math.cos(w1*t+ fir1)+ Um2* math.cos(w2*t+ fir2)
            return (result)

        def Diskret():
            T= 0.001
            dt= 1/(sam*1000)
            x=0
            while (x<= T):
                x+=dt
                signal= Analog(x)
                Analog_L.append(signal)
                Diskret_L.append(signal)
                Time_L.append(x)

        def Signal_V():
            T=0.001
            dt= 1/(sam*5000)

            x=0
            while (x<= T):
                x+=dt
                y= 0
                rec= 0
                while (y<len(Diskret_L)):
                    
                    ti=Time_L[y]
                    if (x- ti == 0): 
                        rec= Diskret_L[y]
                        break
                    sinc= math.sin(math.pi* sam* 1000* (x-ti))/(math.pi* sam* 1000* (x-ti))
                    rec+= Diskret_L[y]* sinc
                    y+=1
                    
                Signal_L.append(rec)

        def Signal_Time():
            if (len(Signal_L)>0):
                dtr= Time_L[-1]/(len(Signal_L)-1)
                i=0
                while (i<len(Signal_L)):
                    i+=1
                    x= i*dtr
                    Time_SL.append(x)
                    



        Diskret()
        Signal_V()
        Signal_Time()
        plt.plot(Time_L,Diskret_L, color='blue', marker='o', markersize=3, label ='Дискретный сигнал')
        plt.plot(Time_L,Analog_L, color='green', label ='Аналоговый сигнал')
        plt.plot(Time_SL, Signal_L,"b--", color='red', label ='Восстановленный сигнал')

    
        plt.xlabel('Время, с')
        plt.ylabel('Амплитуда.')
        plt.legend()
        plt.title('График')
        plt.grid(True)
        plt.savefig("graf.png")


        self.label_8.setPixmap(QtGui.QPixmap("graf.png"))

    
    def Vihod(self):
        quit()

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())
