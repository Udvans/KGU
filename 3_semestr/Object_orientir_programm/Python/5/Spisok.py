class Separator:
    def __init__(self):
        self.Schet_Z=False
        self.Schet_Positive=[]
        self.Schet_Negative=[]

    def add(self, Hp):
        if(Hp>0):
            self.Schet_Positive.append(Hp)
        elif(Hp<0):
            self.Schet_Negative.append(Hp)
        else:
            self.Schet_Z=True

    def positive(self):
        return(self.Schet_Positive)

    def negative(self):
        return(self.Schet_Negative)

    def exist_zero(self):
        return(self.Schet_Z)


sep = Separator()
sep.add(1)
sep.add(2)
sep.add(-2)
sep.add(-6)
sep.add(0)
print(sep.positive())
print(sep.negative())
print(sep.exist_zero())