class TicTacToe:

    def __init__(self, must ='x'):
        self.Game=True
        self.vibor= must
        self.mast= 'x'
        if self.vibor =='0': 
            self.mast='0' 
        else:
            self.mast='x'
        self.tab = [['.','.','.'],['.','.','.'],['.','.','.']]

    def win(self):
        if (self.tab[0][0] == self.tab[0][1] == self.tab[0][2] == self.mast) or \
          (self.tab[1][0] == self.tab[1][1] == self.tab[1][2] == self.mast) or \
          (self.tab[2][0] == self.tab[2][1] == self.tab[2][2] == self.mast) or \
          (self.tab[0][0] == self.tab[1][0] == self.tab[2][0] == self.mast) or \
          (self.tab[0][1] == self.tab[1][1] == self.tab[2][1] == self.mast) or \
          (self.tab[0][2] == self.tab[1][2] == self.tab[2][2] == self.mast) or \
          (self.tab[0][0] == self.tab[1][1] == self.tab[2][2] == self.mast) or \
          (self.tab[0][2] == self.tab[1][1] == self.tab[2][0] == self.mast):
            if (self.mast == 'x'):
                print('Победитель - X')
                self.Game=False
            elif (self.mast == '0'):
                print('Победитель - 0')
                self.Game=False
        elif(self.tab[0][0] != '.') and (self.tab[0][1] != '.') and (self.tab[0][2] != '.') and \
            (self.tab[1][0] != '.') and (self.tab[1][1] != '.') and (self.tab[1][2] != '.') and \
            (self.tab[2][0] != '.') and (self.tab[2][1] != '.') and (self.tab[2][2] != '.'):
            print("Ничья")
            self.Game=False

    def make_to_move(self,r: int,c: int):
        if (0 < r < 4) and (0 < c < 4) and (self.tab[r-1][c-1] == '.') and (self.Game==True):
            self.tab[r-1][c-1] = self.mast
            self.win()
            if(self.mast == 'x'):
                self.mast = '0'
            elif(self.mast == '0'):
                self.mast = 'x'
        else:
            print('Ход не может быть выполнен')

    def show_table(self):
        print(''.join(self.tab[0]))
        print(''.join(self.tab[1]))
        print(''.join(self.tab[2]))

    def restart(self):
        self.tab = [['.','.','.'],['.','.','.'],['.','.','.']]
        if (self.vibor == '0'):
            self.mast = '0'
        else:
            self.mast = 'x'
        self.Game = True