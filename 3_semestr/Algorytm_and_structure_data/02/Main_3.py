aktiv_element= None
schet= 0
all_element= []
free= []

class Zayavka():
    def __init__(self, Pyn, Num, Name, Date):
        self.Pynkt= Pyn # Пункт назначения
        self.Nomer= Num # Номер рейса
        self.Imya= Name # Фамилия и имя
        self.Data= Date # Дата вылета
        self.Doch_1= None # Следуйщий элемент 
        self.Doch_2= None # Следуйщий элемент 
        self.Papa= None # Предидущий элемент
        self.Schetchik= schet # Нумерация


class Obrabotchik():
    def __init__(self, Zaya):
        self.Zayavleniye= Zaya

    def skleyka(self):
        global aktiv_element
        global schet
        global free
        global all_element

        all_element.append(self.Zayavleniye)
        if (aktiv_element == None):
            aktiv_element= self.Zayavleniye
            free.append(self.Zayavleniye.Doch_1)
            free.append(self.Zayavleniye.Doch_2)

            print("Заявка оставлена! \n")

        else:
            self.Zayavleniye.Papa= free[0]
            print(free[0])
            free[0]= self.Zayavleniye
            free.append(self.Zayavleniye.Doch_1)
            free.append(self.Zayavleniye.Doch_2)
            free.pop(0)
        schet+= 1


def Fear():
    global all_element
    Perebor= all_element
    x=0
    if (not Perebor):
        print("Список заявок пуст. \n")
    else:
        while (len(all_element) > x):
            print (Perebor[x].Schetchik,"/", Perebor[x].Pynkt,"/", Perebor[x].Nomer,"/", Perebor[x].Imya,"/", Perebor[x].Data)
            x+=1


def Kill():
    global all_element
    print("Выберите номер заявки под удаление. \n")
    Fear()

    Shoot= all_element

    if (not Shoot):
        print("Удалять нечего. \n")

    else:
        Vibor_D= int(input(": "))
        d= 0
        print(Shoot[d].Schetchik)
        while (len(Shoot)> d) or (Shoot[d].Schetchik != Vibor_D) : 
            
            if (Shoot[d].Schetchik == Vibor_D):
                all_element.remove(Shoot[d])
                break
                
            else:
                d+=1
     
        
def Yandex():
     global all_element
     Medved= all_element
     Lisa= input("Введите нужный номер рейса: ")
     Volk= input("Введите нужную дату: ")

     if (not Medved):
         print("Список пуст, нужных элементов нету.")
     else:
         z= 0
         while (len(Medved)>z):
             if (Medved[z].Nomer == Lisa) and (Medved[z].Data == Volk):
                 print (Medved[z].Schetchik,"/", Medved[z].Pynkt,"/", Medved[z].Nomer,"/", Medved[z].Imya,"/", Medved[z].Data)
                 z+=1
             else:
                 z+=1


def MainMenu():
    print("Выберите операцию, которую хотите произвести: \n")
    print("1. Добавить заявку. \n2. Удалить заявку. \n3. Найти заявку по померу рейса и \
дате вылета. \n4. Вывод всех заявок. \n5. Выйти с программы. \n")

    Vibor= input(": ")

    if (Vibor == "1"):
        Moskva= input("Введите пожалуйста пункт назначения: ")
        Nomerok= input("Введите номер рейса: ")
        Fio= input("Введите вашу фамилию и инициалы: ")
        Vremya= input("Введите желаемое время вылета: ")
        Filter= Zayavka(Moskva, Nomerok, Fio, Vremya)

        Terminator= Obrabotchik(Filter)
        Terminator.skleyka()

        MainMenu()

    elif (Vibor == "2"):
        Kill()
        MainMenu()

    elif (Vibor == "3"):
        Yandex()
        MainMenu()

    elif (Vibor == "4"):
        print("Это весь список: \n")
        Fear()
        MainMenu()

    elif (Vibor == "5"):
        quit()

    else:
        print("Пожалуйста, выберите корректный вариант.")
        MainMenu()
      
        
print("Привет!\n")
MainMenu()