 # -*- coding: utf-8 -*-

from ast import Pass
from PyQt5 import QtCore, QtGui, QtWidgets
import math 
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
        self.textEdit.setGeometry(QtCore.QRect(10, 10, 440, 100))
        font = QtGui.QFont()
        font.setPointSize(16)
        self.textEdit.setFont(font)
        self.textEdit.setObjectName("textEdit")
        self.Button_Rass = QtWidgets.QPushButton(self.centralwidget)
        self.Button_Rass.setGeometry(QtCore.QRect(10, 120, 280, 80))
        font = QtGui.QFont()
        font.setPointSize(21)
        self.Button_Rass.setFont(font)
        self.Button_Rass.setObjectName("Button_Rass")
        self.Button_Exit = QtWidgets.QPushButton(self.centralwidget)
        self.Button_Exit.setGeometry(QtCore.QRect(10, 220, 281, 151))
        self.Button_Exit.setText("")
        icon1 = QtGui.QIcon()
        icon1.addPixmap(QtGui.QPixmap("Material/exit.jpg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.Button_Exit.setIcon(icon1)
        self.Button_Exit.setIconSize(QtCore.QSize(290, 210))
        self.Button_Exit.setObjectName("Button_Exit")
        self.Teoriya = QtWidgets.QTextBrowser(self.centralwidget)
        self.Teoriya.setGeometry(QtCore.QRect(10, 400, 1001, 351))
        self.Teoriya.setObjectName("Teoriya")
        self.label = QtWidgets.QTextBrowser(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(470, 10, 540, 360))
        font = QtGui.QFont()
        font.setPointSize(12)
        self.label.setFont(font)
        self.label.setAutoFillBackground(True)
        self.label.setAlignment(QtCore.Qt.AlignCenter)
        self.label.setObjectName("label")
        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

        self.Run()

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Кодирование Хаффмана"))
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
        self.label.setText(_translate("MainWindow", "//"))

    def Run(self): 
        self.Button_Rass.clicked.connect(lambda: self.Korea())
        self.Button_Exit.clicked.connect(lambda: self.Vihod())
        

    def Korea(self):
        if (self.textEdit.toPlainText()== ""):
            error= QMessageBox()
            error.setWindowTitle("Ошибка")
            error.setText("Что-то пошло не так.")
            error.setIcon(QMessageBox.Warning)
            error.setStandardButtons(QMessageBox.Ok)
            error.exec_()

        else:

            Spisok= []
            Spisok_2= []
            Spisok_3= set()
            Spisok_4=[]
            Spisok_5=[]
            
            Spisok_6=[]
            Spisok_7=[]


            class Symvol:
                def __init__(self, znak, num):
                    self.znak = znak
                    self.num = num

            for x in self.textEdit.toPlainText():
                Spisok+= x

            
            for w in Spisok:
                if (w in Spisok_2):
                    for q in Spisok_3:
                        if (q.znak == w):
                            q.num+=1
                else:
                    Slovo= Symvol(w, 1)
                    Spisok_2.append(w)
                    Spisok_3.add(Slovo)

            for t in Spisok_3:
                Spisok_4.append([t.num, t.znak])
                Spisok_5= sorted(Spisok_4, reverse= True)
            Spisok_5r=sorted(Spisok_4, reverse= True)

            def Lore():
                Frost= Spisok_5[-1][0]+ Spisok_5[-2][0]
                Sym= Spisok_5[-1][1]+ Spisok_5[-2][1]
                Spisok_6.append([Spisok_5[-1][1], "0"])
                Spisok_6.append([Spisok_5[-2][1], "1"])
                Spisok_5.pop(-1)
                Spisok_5.pop(-1)
                Spisok_5.append([Frost, Sym])
                

            while (len(Spisok_5) >1):
                Lore()
                Spisok_5= sorted(Spisok_5, reverse= True)
           
            

            for l in Spisok_6:
                if (l[0] in Spisok_2):
                    Spisok_7.append(l)
                else:
                    for ttt in Spisok_7:
                        if (ttt[0] in l[0]):
                            ttt[1]+= l[1]
                        else:
                            pass

            for r in Spisok_7:
                fef= r[1][::-1]
                r[1]= fef
              
                
            Chas= ""
            for m in Spisok_5r:
                if (m[0] == " "):
                    Chas+= "Пробел "
                    Chas+= str(m[1])
                    Chas+= "\n"
                elif (m[0] == "\n"):
                    Chas+= "Перенос строки "
                    Chas+= str(m[1])
                    Chas+= "\n"
                else:
                    Chas+= str(m[0])
                    Chas+= " "
                    Chas+= str(m[1])
                    Chas+= "\n"
            Chas+="\n"


            Codes= ""
            for y in Spisok_7:
                if (y[0] == " "):
                    Codes+= "Пробел "
                    Codes+= y[1]
                    Codes+= "\n"
                elif (y[0] == "\n"):
                    Codes+= "Перенос строки "
                    Codes+= y[1]
                    Codes+= "\n"
                else:
                    Codes+= y[0]
                    Codes+= " "
                    Codes+= y[1]
                    Codes+= "\n"
            Codes+="\n"

            Ctext= Spisok
            Rtext=""
            for ct in Ctext:
                for cx in Spisok_7:
                    if (cx[0]== ct):
                        Rtext+= cx[1]
            

            KodeS= len(Spisok)
            KodeR= len(Rtext)
            Koeff= 100*(1-(KodeR/(8* KodeS)))

            Srednee=[]
            for fv in Spisok_7:
                Srednee.append(len(fv[1]))
            if (Srednee == []):
                Sotvet= "0"
            else:
                Sotvet= sum(Srednee)/len(Srednee)
           

            
            result= ""
            result+= "Исходный текст: "
            result+= str(self.textEdit.toPlainText())
            result+="\n"
            result+="Частоты символов: \n"
            result+=Chas
            result+="Коды Хаффмана: \n"
            result+=Codes
            result+="Закодированный текст: "
            result+= (Rtext+ "\n")
            result+="Длинна исходного текста: "
            result+=str(KodeS)
            result+="\nДлинна закодированного сообщения: "
            result+=str(KodeR)
            result+="\nКоэффициент сжатия: "
            result+= str(Koeff)
            result+="\nСредняя длинна кодового слова: "
            result+= str(Sotvet)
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
