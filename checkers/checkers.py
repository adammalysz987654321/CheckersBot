import numpy as np
from enum import Enum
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
    def __init__(self, all_pos:list[int] ,all_rid:list[int]) -> None:
        self.all_pos = all_pos
        self.all_rid = all_rid
class Board:
    def __init__(self,board:list[list[Pieces]],player:Player):
        self.board = board
        self.player = player

    def base_board(self):
        self.board.clear()
        for i in range(3):
            self.board.append([Pieces.WHITE,Pieces.WHITE,Pieces.WHITE,Pieces.WHITE])
        for i in range(2):
            self.board.append([Pieces.EMPTY,Pieces.EMPTY,Pieces.EMPTY,Pieces.EMPTY])
        for i in range(3):
            self.board.append([Pieces.BLACK,Pieces.BLACK,Pieces.BLACK,Pieces.BLACK])
    def forward_moves(self)->list[Move]:
        moves:list[Move]= []
        if(self.player==Player.WHITE):
            for y in range(0,7):
                for x in range(4):

