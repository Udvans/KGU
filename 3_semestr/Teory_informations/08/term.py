 # -*- coding: utf-8 -*-

from PyQt5 import QtCore, QtGui, QtWidgets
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
        self.Fone = QtWidgets.QLabel(self.centralwidget)
        self.Fone.setGeometry(QtCore.QRect(0, 0, 1920, 1100))
        self.Fone.setText("")
        self.Fone.setPixmap(QtGui.QPixmap("Material/iii.jpg"))
        self.Fone.setScaledContents(True)
        self.Fone.setObjectName("Fone")
        self.textEdit = QtWidgets.QTextEdit(self.centralwidget)
        self.textEdit.setGeometry(QtCore.QRect(10, 45, 650, 95))
        font = QtGui.QFont()
        font.setPointSize(16)
        self.textEdit.setFont(font)
        self.textEdit.setObjectName("textEdit")
        self.Button_Rass = QtWidgets.QPushButton(self.centralwidget)
        self.Button_Rass.setGeometry(QtCore.QRect(10, 650, 411, 100))
        font = QtGui.QFont()
        font.setPointSize(21)
        self.Button_Rass.setFont(font)
        self.Button_Rass.setObjectName("Button_Rass")
        self.Button_Exit = QtWidgets.QPushButton(self.centralwidget)
        self.Button_Exit.setGeometry(QtCore.QRect(449, 650, 210, 100))
        self.Button_Exit.setText("")
        icon1 = QtGui.QIcon()
        icon1.addPixmap(QtGui.QPixmap("Material/exit.jpg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.Button_Exit.setIcon(icon1)
        self.Button_Exit.setIconSize(QtCore.QSize(212, 210))
        self.Button_Exit.setObjectName("Button_Exit")
        self.Teoriya = QtWidgets.QTextBrowser(self.centralwidget)
        self.Teoriya.setGeometry(QtCore.QRect(679, 240, 331, 511))
        self.Teoriya.setObjectName("Teoriya")
        
        self.textBrowser = QtWidgets.QTextBrowser(self.centralwidget)
        self.textBrowser.setGeometry(QtCore.QRect(679, 10, 331, 221))
        self.textBrowser.setObjectName("textBrowser")
        font = QtGui.QFont()
        font.setPointSize(12)
        self.textBrowser.setFont(font)
        self.tableWidget = QtWidgets.QTableWidget(self.centralwidget)
        self.tableWidget.setGeometry(QtCore.QRect(10, 200, 650, 441))
        font = QtGui.QFont()
        font.setFamily("Times New Roman")
        font.setPointSize(9)
        self.tableWidget.setFont(font)
        self.tableWidget.setAutoFillBackground(False)
        self.tableWidget.setObjectName("tableWidget")
        self.tableWidget.setColumnCount(4)
        self.tableWidget.setRowCount(0)
        item = QtWidgets.QTableWidgetItem()
        font = QtGui.QFont()
        font.setPointSize(10)
        item.setFont(font)
        self.tableWidget.setHorizontalHeaderItem(0, item)
        item = QtWidgets.QTableWidgetItem()
        font = QtGui.QFont()
        font.setPointSize(10)
        item.setFont(font)
        self.tableWidget.setHorizontalHeaderItem(1, item)
        item = QtWidgets.QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(2, item)
        item = QtWidgets.QTableWidgetItem()
        font = QtGui.QFont()
        font.setPointSize(7)
        item.setFont(font)
        self.tableWidget.setHorizontalHeaderItem(3, item)
        self.tableWidget.horizontalHeader().setVisible(True)
        self.tableWidget.horizontalHeader().setCascadingSectionResizes(False)
        self.tableWidget.horizontalHeader().setDefaultSectionSize(157)
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(10, 155, 650, 45))
        font = QtGui.QFont()
        font.setPointSize(13)
        self.label.setFont(font)
        self.label.setAutoFillBackground(True)
        self.label.setAlignment(QtCore.Qt.AlignCenter)
        self.label.setObjectName("label")
        self.label_2 = QtWidgets.QLabel(self.centralwidget)
        self.label_2.setGeometry(QtCore.QRect(10, 5, 650, 40))
        font = QtGui.QFont()
        font.setPointSize(13)
        self.label_2.setFont(font)
        self.label_2.setAutoFillBackground(True)
        self.label_2.setAlignment(QtCore.Qt.AlignCenter)
        self.label_2.setObjectName("label_2")
        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)
        
        self.Run()

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Метод LZW"))
        self.Button_Rass.setText(_translate("MainWindow", "Рассчёт"))
        self.Teoriya.setHtml(_translate("MainWindow", "<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"</style></head><body style=\" font-family:\'MS Shell Dlg 2\'; font-size:8.25pt; font-weight:400; font-style:normal;\">\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:10pt;\">МЕТОД ХАФФМАНА</span></p>\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:10pt;\">Пусть дан источник без памяти [A, p(s)]. Источник [A, p(s)] порождает буквы a₁, a₂, ..., aₙ с вероятностями p₁, p₂, ..., pₙ. Вероятности p₁, p₂, ..., pₙ упорядочены по убыванию p₁ ≥ p₂ ≥ ... ≥ pₙ. Требуется построить двоичный код с минимальной средней длиной.</span></p>\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:10pt;\">СВОЙСТВА ОПТИМАЛЬНОГО КОДА:</span></p>\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:10pt;\">Лемма 6.1. В оптимальном коде длины lᵢ кодовых слов aᵢ не убывают, то есть: l₁ ≤ l₂ ≤ ... ≤ lₘ</span></p>\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:10pt;\">Лемма 6.2. Существует оптимальный префиксный код, в котором двум наименее вероятным буквам aₙ₋₁ и aₙ соответствуют кодовые слова, имеющие одинаковую длину и различающиеся лишь в последнем разряде.</span></p>\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:10pt;\">Лемма 6.3. Если префиксный код для редуцированного источника является оптимальным, то и код для исходного источника A, построенный указанным способом, также будет оптимальным.</span></p>\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:10pt;\">АЛГОРИТМ ХАФФМАНА:</span></p>\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:10pt;\">I. Построение последовательности редуцированных источников:</span></p>\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:10pt;\">   1. Буквы источника располагаем в порядке убывания вероятностей</span></p>\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:10pt;\">2. Две наименее вероятные буквы склеиваем в одну букву редуцированного источника</span></p>\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:10pt;\">3. Приписываем этой букве суммарную вероятность склеенных букв</span></p>\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:10pt;\">4. Переходим к пункту 1, если алфавит редуцированного источника состоит из двух или более букв</span></p>\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:10pt;\">II. Построение кодового дерева и соответствующего оптимального кода:</span></p>\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:10pt;\"> - Проводим рёбра, соединяющие буквы в алфавитах последовательных редуцированных источников</span></p>\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:10pt;\">- Получаем граф-дерево, в котором буквы исходного источника являются концевыми вершинами</span></p>\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:10pt;\">- Помечаем построенные рёбра метками из алфавита B = {0,1}</span></p>\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:10pt;\">- Прослеживаем эти метки при движении от корня дерева к концевой вершине</span></p>\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:10pt;\">- В итоге получаем кодовое слово, соответствующее букве исходного алфавита</span></p>\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:10pt;\">СВОЙСТВА АЛГОРИТМА:</span></p>\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:10pt;\">• Алгоритм Хаффмана всегда приводит к построению оптимального множества кодовых слов</span></p>\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:10pt;\">• Никакое другое множество не имеет меньшего среднего числа символов на букву алфавита A</span></p>\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:10pt;\">• Для любого источника все наборы кодовых слов, удовлетворяющие приведённым условиям, дают одну и ту же среднюю длину кодового слова</span></p>\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:10pt;\">ПРИМЕЧАНИЕ:</span></p>\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:10pt;\">Алгоритм Хаффмана гарантирует однозначное построение кода с наименьшим для данного распределения вероятностей средним числом символов на букву.</span></p>\n"
"<p align=\"center\" style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-size:10pt;\"><br /></p></body></html>"))
        self.textBrowser.setHtml(_translate("MainWindow", "<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"</style></head><body style=\" font-family:\'MS Shell Dlg 2\'; font-size:8.25pt; font-weight:400; font-style:normal;\">\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\">//</p></body></html>"))
        item = self.tableWidget.horizontalHeaderItem(0)
        item.setText(_translate("MainWindow", "Символ алфавита"))
        item = self.tableWidget.horizontalHeaderItem(1)
        item.setText(_translate("MainWindow", "Вероятность"))
        item = self.tableWidget.horizontalHeaderItem(2)
        item.setText(_translate("MainWindow", "Кодовая комбинация"))
        item = self.tableWidget.horizontalHeaderItem(3)
        item.setText(_translate("MainWindow", "Длинна кодовой комбинации"))
        self.label.setText(_translate("MainWindow", "Таблица кодирования сообщения"))
        self.label_2.setText(_translate("MainWindow", "Поле ввода"))
        self.textBrowser.setText(_translate("MainWindow", "//"))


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
            Spisok_2.append(["#", 0])
            Slovo= self.textEdit.toPlainText()
            for x in self.textEdit.toPlainText(): # Считываем значение
                Spisok+= x 
                SpisokA+=x

            Alpha= list('АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯабвгдеёжзийклмнопрстуфхцчшщъыьэюя .-')
            Stok= len(Spisok)*5
            VesLZW=5
            Control= 1

            for x in Alpha:
                Spisok_2.append([x, Control])
                Control+= 1

            SpisokA.pop(0)
            w= Spisok[0]
            while (w!= "#"):
                for k in SpisokA:
                    if (w+k in Alpha):
                        w= w+k
                    
                    else:
                        Spisok_2.append([str(w+k), Control])
                        if (Control>31): VesLZW+= 6
                        else: VesLZW+= 5
                        Alpha.append(str(w+k))
                        w=k
                        Control+=1
            
            
            Spisok_2= Spisok_2[::-1]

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
            self.textBrowser.setText(result)
            '''
            # Резервные списки и множество, класс для дальнейшего кода
            Spisok= []
            SpisokA=[]
            Spisok_2= []
            Spisok_3= set()
            Spisok_4=[]
            Spisok_5=[]
            Spisok_6=[]
            Spisok_7=[]
            Spisok_8=[]
            Spisok_9=[]


            class Symvol:
                def __init__(self, znak, num):
                    self.znak = znak
                    self.num = num


            for x in self.textEdit.toPlainText(): # Считываем значение
                Spisok+= x 
                SpisokA+=x
           
            SpisokA.pop(0)
            w= Spisok[0]

            for k in SpisokA:
                
                if (w+k in Spisok):
                    a= str(w+k)
                    Spisok.append(a)
                    w= w+k
                    
                    
                else:
                    a= str(w+k)
                    Spisok.append(a)
                    w=k
            
            
            #print(Spisok)


            for w in Spisok: # По итогу перебора получаем множество из эл-ов с символами и частотой появления
                if (w in Spisok_2):
                    for q in Spisok_3:
                        if (q.znak == w):
                            q.num+=1
                else:
                    Slovo= Symvol(w, 1)
                    Spisok_2.append(w)
                    Spisok_3.add(Slovo)

            for v in Spisok_3: # Частоты в вероятности
                v.num= round(v.num/len(Spisok), 5)

            for t in Spisok_3:
                Spisok_4.append([t.num, t.znak])
                Spisok_5= sorted(Spisok_4, reverse= True)
            Spisok_5r=sorted(Spisok_4, reverse= True) # Сортировка по убыванию вероятностей

            #print(Spisok_5r)
            self.tableWidget.setRowCount(len(Spisok_3))

            row=0
            for elem in Spisok_5:
                if (elem[1] == " "):
                    self.tableWidget.setItem(row, 0, QtWidgets.QTableWidgetItem("Пробел"))
                elif (elem[1] == "\t"):
                    self.tableWidget.setItem(row, 0, QtWidgets.QTableWidgetItem("Таб"))
                elif (elem[1] == "\n"):
                    self.tableWidget.setItem(row, 0, QtWidgets.QTableWidgetItem("Перенос строки"))
                else:
                    self.tableWidget.setItem(row, 0, QtWidgets.QTableWidgetItem(elem[1]))

                self.tableWidget.setItem(row, 1, QtWidgets.QTableWidgetItem(str(elem[0])))
                row= row+1
            
            
            def Lore(): # Функция для забора двух менее вероятных событий, и объеденение их в одно с присваниванием ребра дерева
                Frost= Spisok_5[-1][0]+ Spisok_5[-2][0]
                Sym= Spisok_5[-1][1]+ Spisok_5[-2][1]
                if (Sym in Spisok_9):
                    Spisok_5.pop(-1)
                    Spisok_5.pop(-1)
                    Spisok_5.append([Frost, Sym]) 
                else:
                    Spisok_9.append(Sym)
                    Spisok_6.append([Spisok_5[-1][1], "0"])
                    Spisok_6.append([Spisok_5[-2][1], "1"])
                    Spisok_5.pop(-1)
                    Spisok_5.pop(-1)
                    Spisok_5.append([Frost, Sym]) 
                    
                
                
            
            while (len(Spisok_5) >1):
                Lore() # Проход функцией по всем значениям
                Spisok_5= sorted(Spisok_5, reverse= True)
            
            print(Spisok_6)
            
            for l in Spisok_6: # Перебор для удаления лишних значений, и формировании кодов Хаффмана
                if (l[0] in Spisok_5r):
                    Spisok_7.append(l)
                else:
                    for ttt in Spisok_7:
                        if (ttt[0] in l[0]):
                            ttt[1]+= l[1]
                        else:
                            pass

            for r in Spisok_7: # Перебор для "переворачивания" кода Хаффмана в удобочитаемую форму
                fef= r[1][::-1]
                r[1]= fef
            
            Spisok_7= Spisok_7[::-1]
            
            
            c= 0
            for f in Spisok_5r:
                if (c< len(Spisok_3)):
                    c+=1
                    Spisok_8.append(f)

            #print(Spisok_8)

            sow= 0
            for m in Spisok_7:
                self.tableWidget.setItem(sow, 2, QtWidgets.QTableWidgetItem(str(m[1])))
                sow+=1
            
            Ctext= Spisok
            Rtext=""
            for ct in Ctext: # Перебор для формирования закодированного сообщения
                for cx in Spisok_7:
                    if (cx[0]== ct):
                        Rtext+= cx[1]
            

            KodeS= len(Spisok)
            KodeR= len(Rtext)
            Koeff= 100*(1-(KodeR/(8* KodeS)))

            Srednee=[] # Определение средней длинны строки
            for fv in Spisok_7:
                Srednee.append(len(fv[1]))
            if (Srednee == []):
                Sotvet= "0"
            else:
                Sotvet= sum(Srednee)/len(Srednee)

            wow= 0
            for o in Srednee:
                self.tableWidget.setItem(wow, 3, QtWidgets.QTableWidgetItem(str(o)))
                wow+=1
           

            
            result= ""
            result+= "Исходный текст: "
            result+= str(self.textEdit.toPlainText())
            result+="\n"
            
            result+="Закодированный текст: "
            result+= (Rtext+ "\n")
            result+="Длинна исходного текста: "
            result+=str(KodeS)
            result+="\nДлинна закодированного сообщения: "
            result+=str(KodeR, )
            result+="\nКоэффициент сжатия: "
            result+= str(round(Koeff, 3))
            result+="\nСредняя длинна кодового слова: "
            result+= str(round(Sotvet, 3))
            self.textBrowser.setText(result)
            '''
            

            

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