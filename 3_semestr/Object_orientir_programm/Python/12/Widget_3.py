class QWidget:
    def __init__(self,wi, he):
        self.wight= wi
        self.height= he
        self.x= 0
        self.y= 0
    def get_size(self):
        return (self.wight,self.height)

    def move(self,x=0,y=0):
        self.Mesto=(x,y)

    def get_current_location(self):
        return (self.x, self.y)

class QPushButton(QWidget):
    def push(self):
        print("На меня нажали")

class QCheckBox(QPushButton):
    def push(self):
        print("Check")