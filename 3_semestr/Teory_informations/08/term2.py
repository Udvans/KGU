 # -*- coding: utf-8 -*-

from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QMessageBox


from PyQt5 import QtCore, QtGui, QtWidgets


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
        self.Fone.setGeometry(QtCore.QRect(0, 0, 1920, 1100))
        self.Fone.setText("")
        self.Fone.setPixmap(QtGui.QPixmap("Material/iii.jpg"))
        self.Fone.setScaledContents(True)
        self.Fone.setObjectName("Fone")
        self.textEdit = QtWidgets.QTextEdit(self.centralwidget)
        self.textEdit.setGeometry(QtCore.QRect(10, 60, 440, 101))
        font = QtGui.QFont()
        font.setPointSize(16)
        self.textEdit.setFont(font)
        self.textEdit.setObjectName("textEdit")
        self.Button_Rass = QtWidgets.QPushButton(self.centralwidget)
        self.Button_Rass.setGeometry(QtCore.QRect(470, 640, 270, 110))
        font = QtGui.QFont()
        font.setPointSize(21)
        self.Button_Rass.setFont(font)
        self.Button_Rass.setObjectName("Button_Rass")
        self.Button_Exit = QtWidgets.QPushButton(self.centralwidget)
        self.Button_Exit.setGeometry(QtCore.QRect(755, 640, 255, 110))
        self.Button_Exit.setText("")
        icon1 = QtGui.QIcon()
        icon1.addPixmap(QtGui.QPixmap("Material/exit.jpg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.Button_Exit.setIcon(icon1)
        self.Button_Exit.setIconSize(QtCore.QSize(260, 140))
        self.Button_Exit.setObjectName("Button_Exit")
        self.Teoriya = QtWidgets.QTextBrowser(self.centralwidget)
        self.Teoriya.setGeometry(QtCore.QRect(470, 350, 540, 270))
        self.Teoriya.setObjectName("Teoriya")
        self.label = QtWidgets.QTextBrowser(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(470, 20, 540, 311))
        font = QtGui.QFont()
        font.setPointSize(11)
        self.label.setFont(font)
        self.label.setAutoFillBackground(True)
        self.label.setAlignment(QtCore.Qt.AlignCenter)
        self.label.setObjectName("label")
        self.label_2 = QtWidgets.QLabel(self.centralwidget)
        self.label_2.setGeometry(QtCore.QRect(10, 20, 440, 40))
        font = QtGui.QFont()
        font.setPointSize(15)
        self.label_2.setFont(font)
        self.label_2.setAutoFillBackground(True)
        self.label_2.setAlignment(QtCore.Qt.AlignCenter)
        self.label_2.setObjectName("label_2")
        self.tableWidget = QtWidgets.QTableWidget(self.centralwidget)
        self.tableWidget.setGeometry(QtCore.QRect(10, 240, 440, 210))
        self.tableWidget.setObjectName("tableWidget")
        self.tableWidget.setColumnCount(2)
        self.tableWidget.setRowCount(0)
        item = QtWidgets.QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(0, item)
        item = QtWidgets.QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(1, item)
        self.tableWidget.horizontalHeader().setDefaultSectionSize(215)
        self.tableWidget_2 = QtWidgets.QTableWidget(self.centralwidget)
        self.tableWidget_2.setGeometry(QtCore.QRect(10, 520, 440, 230))
        self.tableWidget_2.setObjectName("tableWidget_2")
        self.tableWidget_2.setColumnCount(2)
        self.tableWidget_2.setRowCount(0)
        item = QtWidgets.QTableWidgetItem()
        self.tableWidget_2.setHorizontalHeaderItem(0, item)
        item = QtWidgets.QTableWidgetItem()
        self.tableWidget_2.setHorizontalHeaderItem(1, item)
        self.tableWidget_2.horizontalHeader().setDefaultSectionSize(215)
        self.label_3 = QtWidgets.QLabel(self.centralwidget)
        self.label_3.setGeometry(QtCore.QRect(10, 200, 440, 40))
        font = QtGui.QFont()
        font.setPointSize(15)
        self.label_3.setFont(font)
        self.label_3.setAutoFillBackground(True)
        self.label_3.setAlignment(QtCore.Qt.AlignCenter)
        self.label_3.setObjectName("label_3")
        self.label_4 = QtWidgets.QLabel(self.centralwidget)
        self.label_4.setGeometry(QtCore.QRect(10, 480, 440, 40))
        font = QtGui.QFont()
        font.setPointSize(15)
        self.label_4.setFont(font)
        self.label_4.setAutoFillBackground(True)
        self.label_4.setAlignment(QtCore.Qt.AlignCenter)
        self.label_4.setObjectName("label_4")
        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)
        
        self.Run()

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Метод LZW"))
        self.textEdit.setHtml(_translate("MainWindow", "<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"</style></head><body style=\" font-family:\'MS Shell Dlg 2\'; font-size:16pt; font-weight:400; font-style:normal;\">\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><br /></p></body></html>"))
        self.Button_Rass.setText(_translate("MainWindow", "Рассчёт"))
        self.Teoriya.setHtml(_translate("MainWindow", "<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"</style></head><body style=\" font-family:\'MS Shell Dlg 2\'; font-size:8.25pt; font-weight:400; font-style:normal;\">\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:12pt;\">Алгоритм Лемпела – Зива – Велча</span></p>\n"
"<p align=\"center\" style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-size:12pt;\"><br /></p>\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:12pt;\">Этап 1. Инициализация словаря всеми возможными односимвольными фразами. Инициализация входной фразы w первым символом сообщения.</span></p>\n"
"<p align=\"center\" style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-size:12pt;\"><br /></p>\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:12pt;\">Этап 2. Считать очередной символ K из кодируемого сообщения.</span></p>\n"
"<p align=\"center\" style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-size:12pt;\"><br /></p>\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:12pt;\">Этап 3. Если КОНЕЦ_СООБЩЕНИЯ, то выдать код для w, иначе закончится предложение.</span></p>\n"
"<p align=\"center\" style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-size:12pt;\"><br /></p>\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:12pt;\">Этап 4. Если фраза wK уже есть в словаре, присвоить входной фразе значение wK и перейти на этап 2, иначе выдать код w, добавить wK в словарь, присвоить входной фразе значение K и перейти на этап 2.</span></p>\n"
"<p align=\"center\" style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-size:12pt;\"><br /></p>\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:12pt;\">Этап 5. Конец.</span></p></body></html>"))
        self.label.setText(_translate("MainWindow", "//"))
        self.label_2.setText(_translate("MainWindow", "Поле ввода."))
        item = self.tableWidget.horizontalHeaderItem(0)
        item.setText(_translate("MainWindow", "Новая запись словаря"))
        item = self.tableWidget.horizontalHeaderItem(1)
        item.setText(_translate("MainWindow", "Кодовая комбинация"))
        item = self.tableWidget_2.horizontalHeaderItem(0)
        item.setText(_translate("MainWindow", "Символ"))
        item = self.tableWidget_2.horizontalHeaderItem(1)
        item.setText(_translate("MainWindow", "Кодовая комбинация"))
        self.label_3.setText(_translate("MainWindow", "Новые записи словаря."))
        self.label_4.setText(_translate("MainWindow", "Алфавит."))

    def Run(self): # Обработчик кнопок
        self.Button_Rass.clicked.connect(lambda: self.Korea())
        self.Button_Exit.clicked.connect(lambda: self.Vihod())
        

    def Korea(self): # Обработчик ошибки при пустом поле ввода
        if (self.textEdit.toPlainText()== ""):
            error= QMessageBox()
            error.setWindowTitle("Ошибка")
            error.setText("Заполните поле ввода!")
            error.setIcon(QMessageBox.Warning)
            error.setStandardButtons(QMessageBox.Ok)
            error.exec_()

        else:
            Spisok= []
            SpisokA=[]
            Spisok_2= []
            Spisok_3=[]
            Spisok_2.append(["#", 0])
            Slovo= self.textEdit.toPlainText()
            for x in self.textEdit.toPlainText(): # Считываем значение
                Spisok+= x 
                SpisokA+=x

            Alpha= list('АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯабвгдеёжзийклмнопрстуфхцчшщъыьэюя .-\t\n')
            Stok= len(Spisok)*7
            VesLZW=5
            Control= 1

            for x in Alpha:
                Spisok_2.append([x, Control])
                Control+= 1

            self.tableWidget_2.setRowCount(len(Spisok_2))
            row=0
            for elem in Spisok_2:
                if (elem[0] == " "):
                    self.tableWidget_2.setItem(row, 0, QtWidgets.QTableWidgetItem("Пробел"))
                elif (elem[0] == "\t"):
                    self.tableWidget_2.setItem(row, 0, QtWidgets.QTableWidgetItem("Таб"))
                elif (elem[0] == "\n"):
                    self.tableWidget_2.setItem(row, 0, QtWidgets.QTableWidgetItem("Перенос строки"))
                else:
                    self.tableWidget_2.setItem(row, 0, QtWidgets.QTableWidgetItem(elem[0]))

                corova= str(bin(elem[1]))
                corova= corova.replace("0b", "")
                while (len(corova)<7):
                    corova= "0"+ corova
                self.tableWidget_2.setItem(row, 1, QtWidgets.QTableWidgetItem(corova))
                row= row+1


            SpisokA.pop(0)
            w= Spisok[0]
            while (w!= "#"):
                for k in SpisokA:
                    if (w+k in Alpha):
                        w= w+k
                    
                    else:
                        Spisok_2.append([str(w+k), Control])
                        Spisok_3.append([str(w+k), Control])
                        if (Control>63): VesLZW+= 7
                        else: VesLZW+= 6
                        Alpha.append(str(w+k))
                        w=k
                        Control+=1
            
            
            Spisok_2= Spisok_2[::-1]


            self.tableWidget.setRowCount(len(Spisok_3))
            Wow=0
            for elem in Spisok_3:
                self.tableWidget.setItem(Wow, 0, QtWidgets.QTableWidgetItem(elem[0]))

                corova= str(bin(elem[1]))
                corova= corova.replace("0b", "")
                while (len(corova)<7):
                    corova= "0"+ corova
                self.tableWidget.setItem(Wow, 1, QtWidgets.QTableWidgetItem(corova))
                Wow= Wow+1




            for t in Spisok_2:
                t[1]= bin(t[1])

            for x in Spisok_2:
                if (x[0] in Slovo):
                    #print("AAAAAAAAAA")
                    Slovo= Slovo.replace(str(x[0]), str(x[1]))
                    
            #print(Alpha)

            
            Slovo= Slovo.replace("0b", "//")

            # YAYEBAKSOBAK#
            print(Spisok_2)
            result=""
            result+= "Закодированное сообщение: "
            result+= str(Slovo)
            result+= "\n"
            result+= "Вес до LZW: "
            result+= str(Stok)
            result+= " бит.\n"
            result+= "Вес после LZW: "
            result+= str(VesLZW)
            result+= " бит.\n"
            self.label.setText(result)

            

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
