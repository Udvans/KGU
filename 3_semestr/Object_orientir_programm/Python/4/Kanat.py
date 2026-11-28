class TugOfWar:
    def __init__(self):
        self.left=0
        self.right=0

    def add_left(self,l):
        self.left+=l

    def add_right(self,r):
        self.right+=r

    def result(self):
        if(self.right>self.left):
            return("R")
        elif(self.right<self.left):
            return("L")
        else:
            return("=")


game = TugOfWar()
game.add_right(1)
game.add_left(1)
print(game.result())