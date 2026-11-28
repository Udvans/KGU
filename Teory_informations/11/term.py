 # -*- coding: utf-8 -*-

import random
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QMessageBox



class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(1024, 868)
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap("Material/Zv2.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        MainWindow.setWindowIcon(icon)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.textBrowser = QtWidgets.QTextBrowser(self.centralwidget)
        self.textBrowser.setGeometry(QtCore.QRect(615, 150, 390, 470))
        self.textBrowser.setObjectName("textBrowser")
        self.pushButton = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton.setGeometry(QtCore.QRect(880, 785, 125, 65))
        self.pushButton.setText("")
        icon1 = QtGui.QIcon()
        icon1.addPixmap(QtGui.QPixmap("Material/exit.jpg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.pushButton.setIcon(icon1)
        self.pushButton.setIconSize(QtCore.QSize(127, 91))
        self.pushButton.setObjectName("pushButton")
        self.pushButton_2 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_2.setGeometry(QtCore.QRect(590, 785, 275, 65))
        font = QtGui.QFont()
        font.setPointSize(15)
        self.pushButton_2.setFont(font)
        self.pushButton_2.setObjectName("pushButton_2")
        self.textEdit = QtWidgets.QTextEdit(self.centralwidget)
        self.textEdit.setGeometry(QtCore.QRect(10, 35, 570, 75))
        font = QtGui.QFont()
        font.setPointSize(12)
        self.textEdit.setFont(font)
        self.textEdit.setObjectName("textEdit")
        self.tableWidget = QtWidgets.QTableWidget(self.centralwidget)
        self.tableWidget.setGeometry(QtCore.QRect(10, 150, 570, 295))
        font = QtGui.QFont()
        font.setPointSize(7)
        self.tableWidget.setFont(font)
        self.tableWidget.setObjectName("tableWidget")
        self.tableWidget.setColumnCount(4)
        self.tableWidget.setRowCount(0)
        item = QtWidgets.QTableWidgetItem()
        font = QtGui.QFont()
        font.setPointSize(12)
        item.setFont(font)
        self.tableWidget.setHorizontalHeaderItem(0, item)
        item = QtWidgets.QTableWidgetItem()
        font = QtGui.QFont()
        font.setPointSize(11)
        item.setFont(font)
        self.tableWidget.setHorizontalHeaderItem(1, item)
        item = QtWidgets.QTableWidgetItem()
        font = QtGui.QFont()
        font.setPointSize(9)
        item.setFont(font)
        self.tableWidget.setHorizontalHeaderItem(2, item)
        item = QtWidgets.QTableWidgetItem()
        font = QtGui.QFont()
        font.setPointSize(7)
        item.setFont(font)
        self.tableWidget.setHorizontalHeaderItem(3, item)
        self.tableWidget.horizontalHeader().setDefaultSectionSize(130)
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(10, 10, 570, 25))
        self.label.setAutoFillBackground(True)
        self.label.setAlignment(QtCore.Qt.AlignCenter)
        self.label.setObjectName("label")
        self.label_2 = QtWidgets.QLabel(self.centralwidget)
        self.label_2.setGeometry(QtCore.QRect(10, 130, 570, 20))
        self.label_2.setAutoFillBackground(True)
        self.label_2.setAlignment(QtCore.Qt.AlignCenter)
        self.label_2.setObjectName("label_2")
        self.tableWidget_2 = QtWidgets.QTableWidget(self.centralwidget)
        self.tableWidget_2.setGeometry(QtCore.QRect(10, 485, 570, 290))
        font = QtGui.QFont()
        font.setPointSize(8)
        self.tableWidget_2.setFont(font)
        self.tableWidget_2.setObjectName("tableWidget_2")
        self.tableWidget_2.setColumnCount(4)
        self.tableWidget_2.setRowCount(0)
        item = QtWidgets.QTableWidgetItem()
        font = QtGui.QFont()
        font.setPointSize(13)
        item.setFont(font)
        self.tableWidget_2.setHorizontalHeaderItem(0, item)
        item = QtWidgets.QTableWidgetItem()
        font = QtGui.QFont()
        font.setPointSize(10)
        item.setFont(font)
        self.tableWidget_2.setHorizontalHeaderItem(1, item)
        item = QtWidgets.QTableWidgetItem()
        font = QtGui.QFont()
        font.setPointSize(10)
        item.setFont(font)
        self.tableWidget_2.setHorizontalHeaderItem(2, item)
        item = QtWidgets.QTableWidgetItem()
        font = QtGui.QFont()
        font.setPointSize(10)
        item.setFont(font)
        self.tableWidget_2.setHorizontalHeaderItem(3, item)
        self.tableWidget_2.horizontalHeader().setDefaultSectionSize(130)
        self.label_3 = QtWidgets.QLabel(self.centralwidget)
        self.label_3.setGeometry(QtCore.QRect(10, 465, 570, 20))
        font = QtGui.QFont()
        font.setPointSize(8)
        self.label_3.setFont(font)
        self.label_3.setAutoFillBackground(True)
        self.label_3.setAlignment(QtCore.Qt.AlignCenter)
        self.label_3.setObjectName("label_3")
        self.pushButton_3 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_3.setGeometry(QtCore.QRect(10, 785, 275, 65))
        font = QtGui.QFont()
        font.setPointSize(16)
        self.pushButton_3.setFont(font)
        self.pushButton_3.setObjectName("pushButton_3")
        self.pushButton_4 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_4.setGeometry(QtCore.QRect(300, 785, 275, 65))
        font = QtGui.QFont()
        font.setPointSize(15)
        self.pushButton_4.setFont(font)
        self.pushButton_4.setObjectName("pushButton_4")
        self.label_4 = QtWidgets.QLabel(self.centralwidget)
        self.label_4.setGeometry(QtCore.QRect(0, 0, 1920, 1080))
        self.label_4.setText("")
        self.label_4.setPixmap(QtGui.QPixmap("Material/roper.jpg"))
        self.label_4.setScaledContents(True)
        self.label_4.setObjectName("label_4")
        self.label_5 = QtWidgets.QLabel(self.centralwidget)
        self.label_5.setGeometry(QtCore.QRect(615, 130, 390, 20))
        self.label_5.setAutoFillBackground(True)
        self.label_5.setAlignment(QtCore.Qt.AlignCenter)
        self.label_5.setObjectName("label_5")
        self.label_6 = QtWidgets.QLabel(self.centralwidget)
        self.label_6.setGeometry(QtCore.QRect(615, 10, 390, 25))
        self.label_6.setAutoFillBackground(True)
        self.label_6.setAlignment(QtCore.Qt.AlignCenter)
        self.label_6.setObjectName("label_6")
        self.textBrowser_2 = QtWidgets.QTextBrowser(self.centralwidget)
        self.textBrowser_2.setGeometry(QtCore.QRect(615, 35, 390, 75))
        font = QtGui.QFont()
        font.setPointSize(12)
        self.textBrowser_2.setFont(font)
        self.textBrowser_2.setObjectName("textBrowser_2")
        self.label_7 = QtWidgets.QLabel(self.centralwidget)
        self.label_7.setGeometry(QtCore.QRect(615, 620, 390, 150))
        font = QtGui.QFont()
        font.setPointSize(8)
        self.label_7.setFont(font)
        self.label_7.setAutoFillBackground(True)
        self.label_7.setText("")
        self.label_7.setPixmap(QtGui.QPixmap("Material/Sd.png"))
        self.label_7.setScaledContents(True)
        self.label_7.setAlignment(QtCore.Qt.AlignCenter)
        self.label_7.setObjectName("label_7")
        self.label_4.raise_()
        self.textBrowser.raise_()
        self.pushButton.raise_()
        self.pushButton_2.raise_()
        self.textEdit.raise_()
        self.tableWidget.raise_()
        self.label.raise_()
        self.label_2.raise_()
        self.tableWidget_2.raise_()
        self.label_3.raise_()
        self.pushButton_3.raise_()
        self.pushButton_4.raise_()
        self.label_5.raise_()
        self.label_6.raise_()
        self.textBrowser_2.raise_()
        self.label_7.raise_()
        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

        self.Run()

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Код Хэмминга"))
        self.textBrowser.setHtml(_translate("MainWindow", "<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"</style></head><body style=\" font-family:\'MS Shell Dlg 2\'; font-size:8.25pt; font-weight:400; font-style:normal;\">\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:8pt;\">Код Хэмминга – самоконтролирующийся и самокорректирующийся код. Код Хэмминга построен применительно к двоичной системе счисления.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-size:8pt;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:8pt;\">Алгоритм кода Хэмминга позволяет закодировать информационное сообщение определённым образом и после передачи (например по сети) определить, появилась ли ошибка в сообщении, и, при возможности, восстановить это сообщение. Код Хэмминга состоит из двух частей: первая часть кодирует исходное сообщение, вставляя в него в определённых местах контрольные биты (вычисленные особым образом); вторая часть получает входящее сообщение и заново вычисляет контрольные биты (по тому же алгоритму, что и первая часть).</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-size:8pt;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:8pt;\">Если все вновь вычисленные контрольные биты совпадают с полученными, то сообщение получено без ошибок. В противном случае выводится сообщение об ошибке и при возможности ошибка исправляется .</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-size:8pt;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:8pt;\">Например, сообщение «habr» необходимо передать без ошибок. Для этого сначала нужно сообщение закодировать при помощи кода Хэмминга.</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:8pt;\">Оно представляется в бинарном виде.</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:8pt;\">Определяют длину информационного слова. Пусть длина слова равна 16. Таким образом, необходимо разделить исходное сообщение («habr») на блоки по 16 бит, которые потом кодировать отдельно друг от друга. Так как один символ занимает в памяти 8 бит, то в одно кодируемое слово помещается ровно два ASCII символа. Получаются две бинарные строки по 16 бит.</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:8pt;\">Процесс кодирования распараллеливается, и две части сообщения («ha» и «br») кодируются независимо друг от друга. Необходимо вставить контрольные биты. Они вставляются в строго определённых местах – это позиции с номерами, равными степеням двойки. В примере (при длине информационного слова в 16 бит) это будут позиции 1, 2, 4, 8, 16. Соответственно, получилось 5 контрольных бит. Длина всего сообщения увеличилась на 5 бит. До вычисления самих контрольных бит мы присвоили им значение «0». Вычисление контрольных бит: необходимо вычислить значение каждого контрольного бита. Значение каждого контрольного бита зависит от значений информационных бит, но не от всех, а только от тех, которые этот контрольный бит контролируют. Для того чтобы узнать, за какие биты отвечает каждых контрольный бит, необходимо понять закономерность: контрольный бит с номером N контролирует все последующие N бит через каждые N бит, начиная с позиции N.</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:8pt;\">Знаком «X» обозначены биты, которые контролирует контрольный бит, номер которого справа. Например, бит номер 12 контролируется битами с номерами 4 и 8. Чтобы узнать, какими битами контролируется бит с номером N, необходимо разложить N по степеням двойки.</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:8pt;\">Вычисление значения контрольного бита: определяют, сколько среди контролируемых им битов единиц, получают целое число, и если оно чётное, то ставят ноль, в противном случае ставят единицу.</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:8pt;\">Декодирование и исправление ошибок. Закодированное сообщение с ошибкой (11-ый бит передался неправильно).</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:8pt;\">Вторая часть алгоритма заключается в том, что необходимо заново вычислить все контрольные биты (так же, как и в первой части) и сравнить их с контрольными битами, которые получили. Посчитав контрольные биты с неправильным 11-ым битом, получим следующее.</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:8pt;\">Контрольные биты под номерами: 1, 2, 8 не совпадают с такими же контрольными битами, которые получили. Сложив номера позиций неправильных контрольных бит (1+2+8 = 11), получаем позицию ошибочного бита. Инвертировав его и отбросив контрольные биты, получим исходное сообщение в первозданном виде. Аналогично поступают со второй частью сообщения.</span></p></body></html>"))
        self.pushButton_2.setText(_translate("MainWindow", "Исправить ошибки"))
        item = self.tableWidget.horizontalHeaderItem(0)
        item.setText(_translate("MainWindow", "Символ"))
        item = self.tableWidget.horizontalHeaderItem(1)
        item.setText(_translate("MainWindow", "accii код"))
        item = self.tableWidget.horizontalHeaderItem(2)
        item.setText(_translate("MainWindow", "Код Хемминга"))
        item = self.tableWidget.horizontalHeaderItem(3)
        item.setText(_translate("MainWindow", "Закодированный \n символ"))
        self.label.setText(_translate("MainWindow", "Поле ввода"))
        self.label_2.setText(_translate("MainWindow", "Таблица кодирования"))
        item = self.tableWidget_2.horizontalHeaderItem(0)
        item.setText(_translate("MainWindow", "Символ"))
        item = self.tableWidget_2.horizontalHeaderItem(1)
        item.setText(_translate("MainWindow", "Код Хемминга"))
        item = self.tableWidget_2.horizontalHeaderItem(2)
        item.setText(_translate("MainWindow", "Код с ошибкой"))
        item = self.tableWidget_2.horizontalHeaderItem(3)
        item.setText(_translate("MainWindow", "Индекс ошибки"))
        self.label_3.setText(_translate("MainWindow", "Таблица кодирования с ошибкой"))
        self.pushButton_3.setText(_translate("MainWindow", "Рассчёт"))
        self.pushButton_4.setText(_translate("MainWindow", "Внести ошибки"))
        self.label_5.setText(_translate("MainWindow", "Теория"))
        self.label_6.setText(_translate("MainWindow", "Текст с ошибками:"))


    def Run(self):
        self.pushButton_3.clicked.connect(lambda: self.Korea())
        self.pushButton_4.clicked.connect(lambda: self.Kitai())
        self.pushButton_2.clicked.connect(lambda: self.Suomi())
        self.pushButton.clicked.connect(lambda: self.Vihod())
    Proverka=0

    def Hemming(self, kod):
        KSpisok=[]
        result=""

        for x in kod:
            KSpisok+=x

        KSpisok.insert(0, "0")
        KSpisok.insert(1, "0")
        KSpisok.insert(3, "0")
        KSpisok.insert(7, "0")
        KSpisok.insert(15,"0")

        if (((int(KSpisok[2])+ int(KSpisok[4])+ int(KSpisok[6])+ int(KSpisok[8])+ int(KSpisok[10])+ int(KSpisok[12])+ \
            int(KSpisok[14])+ int(KSpisok[16])+ int(KSpisok[18])+ int(KSpisok[20]))%2) == 0):
                KSpisok[0]="1"
        else: KSpisok[0]="0"

        if (((int(KSpisok[1])+ int(KSpisok[2])+ int(KSpisok[5])+ int(KSpisok[6])+ int(KSpisok[9])+ int(KSpisok[10])+ \
            int(KSpisok[17])+ int(KSpisok[18])+ int(KSpisok[13])+ int(KSpisok[14]))%2) == 0):
                KSpisok[1]="1"
        else: KSpisok[1]="0"

        if (((int(KSpisok[3])+ int(KSpisok[4])+ int(KSpisok[5])+ int(KSpisok[6])+ int(KSpisok[11])+ int(KSpisok[12])+ \
            int(KSpisok[20])+ int(KSpisok[19])+ int(KSpisok[13])+ int(KSpisok[14]))%2) == 0):
                KSpisok[3]="1"
        else: KSpisok[3]="0"

        if (((int(KSpisok[7])+ int(KSpisok[8])+ int(KSpisok[9])+ int(KSpisok[10])+ int(KSpisok[11])+ int(KSpisok[12])+int(KSpisok[13])+ int(KSpisok[14]))%2) == 0):
                KSpisok[7]="1"
        else: KSpisok[7]="0"

        if (((int(KSpisok[15])+ int(KSpisok[16])+ int(KSpisok[17])+ int(KSpisok[18])+ int(KSpisok[19])+ int(KSpisok[20]))%2) == 0):
                KSpisok[15]="1"
        else: KSpisok[15]="0"

        ssd=0
        for sai in KSpisok:
            result+=str(sai)
            ssd+=1

        hemm=""
        hemm+= str(KSpisok[0]) + str(KSpisok[1]) + str(KSpisok[3]) + str(KSpisok[7]) + str(KSpisok[15])
        return ([hemm, result])


    def Isprav(self, KodH, kod):
        KodI= self.Hemming(kod)[1]
        KodNew= self.Hemming(kod)
        Index=0
        
        if (KodH[0] != KodNew[0][0]): Index+=1
        if (KodH[1] != KodNew[0][1]): Index+=2
        if (KodH[2] != KodNew[0][2]): Index+=4
        if (KodH[3] != KodNew[0][3]): Index+=8
        if (KodH[4] != KodNew[0][4]): Index+=16

        Spisok=[]
        for x in KodI:
            Spisok.append(x)
        if (str(Spisok[Index-1])=="0"): Spisok[Index-1]="1"
        else: Spisok[Index-1]="0"

        KodI=""
        K1=""
        K2=""
        Kpp= 0
        for x in Spisok:
            if (Kpp == 0) or (Kpp == 1) or (Kpp == 3 ) or (Kpp == 7) or (Kpp == 15) : pass
            else: 
                if (len(K1)<8) : K1+= x 
                else: K2+= x 
            Kpp+=1

        KodI+= chr(int(K1, 2))
        KodI+= chr(int(K2, 2))

        return(str(Index), KodI)



    def Problem(self, kod):
        
        Spisok= []
        for x in kod:
            Spisok+= x 

        dele= random.randint(0, 15)

        if (Spisok[dele] == "0"):
            Spisok[dele] = "1"
        else: 
            Spisok[dele] = "0"

        result=""
        Simvol1=""
        Simvol2=""
        coala=0
        for x in Spisok:
            result+= x 
            if (coala<8): Simvol1+=x
            else: Simvol2+=x
            coala+=1

        Sym1= str(chr(int(Simvol1, 2)))
        Sym2= str(chr(int(Simvol2, 2)))
        ResS= Sym1+Sym2
        self.Rd2+=ResS
        return (result)

    def Korea(self):
        if (self.textEdit.toPlainText()== ""):
            error= QMessageBox()
            error.setWindowTitle("Ошибка")
            error.setText("Заполните поле ввода!")
            error.setIcon(QMessageBox.Warning)
            error.setStandardButtons(QMessageBox.Ok)
            error.exec_()

        else: 
            Spisok= []
            Spisok_2=[]
            self.Spisok_3=[]
            for x in self.textEdit.toPlainText(): # Считываем значение
                Spisok+= x 

            wg= 0
            Sym=""
            for i in Spisok:
                if (ord(i))>128:
                    error= QMessageBox()
                    error.setWindowTitle("Ошибка")
                    error.setText("Используйте английскую раскладку!")
                    error.setIcon(QMessageBox.Warning)
                    error.setStandardButtons(QMessageBox.Ok)
                    error.exec_()
                    break

                if i in Spisok_2: pass

                else: 
                    if (wg == 1):
                        Sym= Sym + i
                        if (Sym in Spisok_2): pass
                        else: Spisok_2.append(Sym)
                        Sym= ""
                        wg= 0
                    else: 
                        Sym= Sym + i
                        wg+= 1

            if (Sym != ""): 
                Spisok_2.append(str(Spisok[-1]+" "))

            self.tableWidget.setRowCount(len(Spisok_2))
            row=0
            for elem in Spisok_2:
                self.tableWidget.setItem(row, 0, QtWidgets.QTableWidgetItem(elem))

                corova= str(bin(ord(elem [0])))
                corova2= str(bin(ord(elem [1])))
                corova= corova.replace("0b", "")
                corova2= corova2.replace("0b", "")
                
                while (len(corova)<8):
                    corova= "0"+ corova

                while (len(corova2)<8):
                    corova2= "0"+ corova2

                
                Sobaka= corova+ " "+ corova2
                Kot= corova+ corova2

                self.Spisok_3.append([elem, Kot])
                self.tableWidget.setItem(row, 1, QtWidgets.QTableWidgetItem(Sobaka))
                self.tableWidget.setItem(row, 2, QtWidgets.QTableWidgetItem(self.Hemming(Kot)[0]))
                self.tableWidget.setItem(row, 3, QtWidgets.QTableWidgetItem(self.Hemming(Kot)[1]))
                row= row+1
            self.Proverka+=1

    def Kitai(self):
        if (self.textEdit.toPlainText()== "") or (self.Proverka<1):
            error= QMessageBox()
            error.setWindowTitle("Ошибка")
            error.setText("Заполните поле ввода и проведите рассчёты!")
            error.setIcon(QMessageBox.Warning)
            error.setStandardButtons(QMessageBox.Ok)
            error.exec_()

        else: 
            self.Rd2=""
            self.tableWidget_2.setRowCount(len(self.Spisok_3))
            row=0
            self.Spisokimport= []
            for elem in self.Spisok_3:

                Hemm= self.Hemming(elem[1])
                Prob=self.Problem(elem[1])
                ProbH= self.Hemming(Prob)
                Ispr= self.Isprav(Hemm[0], Prob)
                self.Spisokimport.append(Ispr[1])

                self.tableWidget_2.setItem(row, 0, QtWidgets.QTableWidgetItem(elem[0]))
                self.tableWidget_2.setItem(row, 1, QtWidgets.QTableWidgetItem(ProbH[0]))
                self.tableWidget_2.setItem(row, 2, QtWidgets.QTableWidgetItem(Prob))
                self.tableWidget_2.setItem(row, 3, QtWidgets.QTableWidgetItem(Ispr[0]))
                row= row+1
            self.Proverka+=1
            self.textBrowser_2.setText(self.Rd2)

    def Suomi(self):
        if (self.textEdit.toPlainText()== "") or (self.Proverka<2):
            error= QMessageBox()
            error.setWindowTitle("Ошибка")
            error.setText("Заполните поле ввода, выполните рассчёты, и внесите ошибку!")
            error.setIcon(QMessageBox.Warning)
            error.setStandardButtons(QMessageBox.Ok)
            error.exec_()

        else: 
            self.Rd2=""
            for s in self.Spisokimport:
                self.Rd2+=s
            self.textBrowser_2.setText(self.Rd2)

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
