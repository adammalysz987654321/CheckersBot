import numpy as np
from enum import Enum
#first are rows than collums
#(0,0) is left bottom corner
#each row has 4 elements and each collumn has 8
#black is on the bottom and starts first

class Pieces(Enum):
    BLACK_QUEEN = 2
    BLACK = 1
    EMPTY=0
    WHITE = -1
    WHITE_QUEEN = -2

class Player(Enum):
    BLACK=1
    WHITE=-1

class Move():
    def __init__(self, all_pos:list[list[int]] ,all_rid:list[list[int]]) -> None:
        self.all_pos = all_pos
        self.all_rid = all_rid

    def __init__(self, all_pos: list[list[int]]) -> None:
        self.all_pos = all_pos
        self.all_rid=[]
    def return_pos(self)->list[list[int]]:
        return self.all_pos

class Board:
    board: list[list[Pieces]]=[]
    player: Player=None
    white_pieces: list[list[int]]
    black_pieces: list[list[int]]
    def __init__(self,board:list[list[Pieces]],player:Player):
        self.board = board
        self.player = player
    def __init__(self,player:Player):
        self.base_board()
        self.player = player
    def return_board(self)->list[list[Pieces]]:
        return self.board
    def return_player(self)->Player:
        return self.player
    def print_board(self)->None:
        for i in range(8):
            _str=""

            for piece in self.board[i]:
                if (i % 2 == 0):
                    _str+="o"
                match piece:
                    case Pieces.WHITE:
                        _str+="w"
                    case Pieces.BLACK:
                        _str+="b"
                    case Pieces.EMPTY:
                        _str+="o"
                    case Pieces.BLACK_QUEEN:
                        _str+="B"
                    case Pieces.WHITE_QUEEN:
                        _str+="W"
                if (i % 2 == 1):
                    _str+="o"
            print(_str)
    def base_board(self):
        self.board.clear()
        for i in range(3):
            self.board.append([Pieces.BLACK, Pieces.BLACK, Pieces.BLACK, Pieces.BLACK])
        for i in range(2):
            self.board.append([Pieces.EMPTY,Pieces.EMPTY,Pieces.EMPTY,Pieces.EMPTY])
        for i in range(3):
            self.board.append([Pieces.WHITE,Pieces.WHITE,Pieces.WHITE,Pieces.WHITE])
    def forward_moves(self)->list[Move]:
        moves:list[Move]= []
        if self.player==Player.BLACK:
            for y in range(0,7,2):
                for x in range(4):
                    if self.board[y+1][x]==Pieces.EMPTY and self.board[y][x]==Pieces.BLACK:
                        moves.append(Move([[y,x],[y+1,x]]))
                for x in range(1,4):
                    if self.board[y+1][x-1]==Pieces.EMPTY and self.board[y][x]==Pieces.BLACK:
                        moves.append(Move([[y,x],[y+1,x-1]]))
            for y in range(1,7,2):
                for x in range(4):
                    if self.board[y+1][x]==Pieces.EMPTY and self.board[y][x]==Pieces.BLACK:
                        moves.append(Move([[y,x],[y+1,x]]))
                for x in range(4):
                    if self.board[y+1][x-1]==Pieces.EMPTY and self.board[y][x]==Pieces.BLACK:
                        moves.append(Move([[y,x],[y+1,x-1]]))
        else:
            for y in range(6, 0, -2):
                for x in range(4):
                    if self.board[y - 1][x ] == Pieces.EMPTY and self.board[y][x]==Pieces.WHITE:
                        moves.append(Move([[y, x], [y - 1, x ]]))
                for x in range(1, 4):
                    if self.board[y - 1][x - 1] == Pieces.EMPTY and self.board[y][x]==Pieces.WHITE:
                        moves.append(Move([[y, x], [y - 1, x - 1]]))
            for y in range(7, 0, -2):
                for x in range(4):
                    if self.board[y - 1][x ] == Pieces.EMPTY and self.board[y][x]==Pieces.WHITE:
                        moves.append(Move([[y, x], [y - 1, x ]]))
                for x in range(4):
                    if self.board[y - 1][x - 1] == Pieces.EMPTY and self.board[y][x]==Pieces.WHITE:
                        moves.append(Move([[y, x], [y - 1, x - 1]]))
        return moves




b=Board(Player.BLACK)
b.print_board()
a=b.forward_moves()
print(1)