aktiv_element= None
schet= 0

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

        if (aktiv_element == None):
            aktiv_element= self.Zayavleniye
            print("Заявка оставлена! \n")
        else:
            self.Zayavleniye.Papa= aktiv_element
            aktiv_element.Doch= self.Zayavleniye
            aktiv_element= self.Zayavleniye
        schet+= 1


def Fear():
    global aktiv_element
    Perebor= aktiv_element
    if (Perebor == None):
        print("Список заявок пуст. \n")
    else:
        while (Perebor != None):
            print (Perebor.Schetchik,"/", Perebor.Pynkt,"/", Perebor.Nomer,"/", Perebor.Imya,"/", Perebor.Data)
            Perebor= Perebor.Papa


def Kill():
    global aktiv_element
    print("Выберите номер заявки под удаление. \n")
    Fear()

    Shoot= aktiv_element
    if (Shoot == None):
        print("Удалять нечего. \n")

    else:
        Vibor_D= int(input(": "))

        while (Shoot != None) or (Shoot.Schetchik != Vibor_D) : 
            
            if (Shoot.Schetchik == Vibor_D):
                
                if (Shoot.Papa == None) and (Shoot.Doch == None):
                    Shoot= None
                    break

                elif (Shoot.Doch == None):
                    Shoot.Papa.Doch= None
                    Shoot= Shoot.Papa
                    break

                elif (Shoot.Papa == None):
                    Shoot.Doch.Papa= None
                    break
                    
                else:
                    Shoot.Papa.Doch= Shoot.Doch
                    Shoot.Doch.Papa= Shoot.Papa
                    break
            else:
                Shoot= Shoot.Papa
                    
        if (Shoot != None):
            while (Shoot.Doch != None):
                Shoot= Shoot.Doch
            
        aktiv_element= Shoot
     
        
def Yandex():
     global aktiv_element
     Medved= aktiv_element
     Lisa= input("Введите нужный номер рейса: ")
     Volk= input("Введите нужную дату: ")

     if (Medved == None):
         print("Список пуст, нужных элементов нету.")
     else:
         while (Medved != None):
             if (Medved.Nomer == Lisa) and (Medved.Data == Volk):
                 print (Medved.Schetchik,"/", Medved.Pynkt,"/", Medved.Nomer,"/", Medved.Imya,"/", Medved.Data)
                 Medved= Medved.Papa
             else:
                 Medved= Medved.Papa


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