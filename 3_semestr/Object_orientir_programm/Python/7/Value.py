class MinValue:

    def __init__(self):
        self.spisok = []

    def add(self, x):
        self.spisok.append(x)

    def get_result(self):
        if (len(self.spisok) < 1):
            return None
        else: 
            return int (min(self.spisok))


class MaxValue:

    def __init__(self):
        self.spisok = []

    def add(self, x):
        self.spisok.append(x)

    def get_result(self):
        if (len(self.spisok) < 1):
            return None
        else: 
            return int (max(self.spisok))


class MeanValue:

    def __init__(self):
        self.spisok = []

    def add(self, x):
        self.spisok.append(x)

    def get_result(self):
        if (len(self.spisok) < 1):
            return None
        else: 
            return float (sum(self.spisok)/len(self.spisok))


class MedianValue:

    def __init__(self):
        self.spisok = []

    def add(self, x):
        self.spisok.append(x)

    def get_result(self):
        self.pik = len(self.spisok) 
        self.ss = sorted(self.spisok)
        if (self.pik < 1):
            return (None)
        elif (1 <= self.pik <= 2):
            return (float (sum(self.ss)/self.pik))
        elif (self.pik > 2):
            if (self.pik %2 == 0):
                return float (((self.ss[int (self.pik/2)-1]) + (self.ss[int (self.pik/2)]))/2)
            else:
                return float (self.ss[int (self.pik/2)])