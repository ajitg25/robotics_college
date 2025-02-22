import tkinter as tk

class TicTacToe:
    def __init__(self, master):
        self.master = master
        self.master.title("Tic Tac Toe")
        self.current_player = 'X'
        self.create_board()
        
    def create_board(self):
        self.board = [['', '', ''] for i in range(3)]
        self.buttons = [[None for j in range(3)] for i in range(3)]
        
        for i in range(3):
            for j in range(3):
                self.buttons[i][j] = tk.Button(self.master, text='', font=('Arial', 40), width=2, height=1, command=lambda row=i, col=j: self.button_click(row, col))
                self.buttons[i][j].grid(row=i, column=j)
                
    def button_click(self, row, col):
        if self.buttons[row][col]['text'] == '':
            self.buttons[row][col]['text'] = self.current_player
            self.board[row][col] = self.current_player
            if self.check_win():
                self.show_win()
            elif self.check_tie():
                self.show_tie()
            else:
                self.toggle_player()
            
    def toggle_player(self):
        if self.current_player == 'X':
            self.current_player = 'O'
        else:
            self.current_player = 'X'
            
    def check_win(self):
        for i in range(3):
            # Check rows
            if self.board[i][0] == self.board[i][1] == self.board[i][2] != '':
                return True
            # Check columns
            if self.board[0][i] == self.board[1][i] == self.board[2][i] != '':
                return True
        # Check diagonals
        if self.board[0][0] == self.board[1][1] == self.board[2][2] != '':
            return True
        if self.board[0][2] == self.board[1][1] == self.board[2][0] != '':
            return True
        return False
        
    def check_tie(self):
        for i in range(3):
            for j in range(3):
                if self.board[i][j] == '':
                    return False
        return True
        
    def show_win(self):
        winner = self.current_player
        tk.messagebox.showinfo("Game Over", f"{winner} wins!")
        self.reset()
        
    def show_tie(self):
        tk.messagebox.showinfo("Game Over", "It's a tie!")
        self.reset()
        
    def reset(self):
        for i in range(3):
            for j in range(3):
                self.buttons[i][j]['text'] = ''
        self.current_player = 'X'
        self.board = [['', '', ''] for i in range(3)]
        
if __name__ == '__main__':
    root = tk.Tk()
    game = TicTacToe(root)
    root.mainloop()
