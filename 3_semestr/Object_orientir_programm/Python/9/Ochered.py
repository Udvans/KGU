class MyQueue:
    def __init__(self,*Che):
        self.Oche= list(Che)

    def append(self,*values):
        self.value=values
        self.Oche.append(self.value)

    def pop(self):
        try:
            return (self.Oche.pop(0)) 
        except IndexError:
            return (None)

    def next(self):
        return (MyQueue(*self.Oche[1::]))

    def __add__(self, other):
        return MyQueue(*(self.Oche + other.Oche))

    def __iadd__(self, other):
        self.Oche += other.Oche
        return (self)

    def __eq__(self, other: "MyQueue"):
        return (self.Oche == other.Oche)

    def __rshift__ (self, other):
        return MyQueue(*self.Oche[other:])

    def __lshift__ (self, other):
        return MyQueue(*self.Oche[:-other])

    def __str__(self):
        self.seim= ' -> '.join(map(str, self.Oche))
        self.storm= '['+str(self.seim)+']'
        return (self.storm)

    def __len__(self):
        return len(self.Oche)

    def __next__(self):
        return (self.next())