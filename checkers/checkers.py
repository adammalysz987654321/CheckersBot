import numpy as np
from enum import Enum

from numpy.ma.core import around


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

    def return_pos(self)->list[list[int]]:
        return self.all_pos

class Board:
    board: list[list[Pieces]]=[]
    player: Player=None
    white_pieces =[]#column row type of piece
    black_pieces =[]

    def __init__(self,board:list[list[Pieces]],player:Player):
        self.board = board
        self.player = player
        self.color_pieces()

    def __init__(self,player:Player):
        self.base_board()
        self.player = player
        self.color_pieces()

    def return_board(self)->list[list[Pieces]]:
        return self.board

    def return_player(self)->Player:
        return self.player

    def print_board(self)->None:
        for i in range(8):
            _str=""

            for piece in self.board[i]:
                if (i % 2 == 1):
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
                if (i % 2 == 0):
                    _str+="o"
            print(_str)

    def base_board(self):
        self.board.clear()
        for i in range(3):
            self.board.append([Pieces.BLACK, Pieces.BLACK, Pieces.BLACK, Pieces.BLACK])
        for i in range(2):
            self.board.append([Pieces.WHITE,Pieces.EMPTY,Pieces.EMPTY,Pieces.EMPTY])
        for i in range(3):
            self.board.append([Pieces.WHITE,Pieces.WHITE,Pieces.WHITE,Pieces.WHITE])

    def color_pieces(self)->None:
        for y in range(8):
            for x in range(4):
                if(self.board[y][x]==Pieces.WHITE):
                    self.white_pieces.append([y,x,Pieces.WHITE])
                elif(self.board[y][x]==Pieces.BLACK):
                    self.black_pieces.append([y, x, Pieces.BLACK])
                elif(self.board[y][x]==Pieces.WHITE_QUEEN):
                    self.white_pieces.append([y, x, Pieces.WHITE_QUEEN])
                elif(self.board[y][x]==Pieces.BLACK_QUEEN):
                    self.black_pieces.append([y, x, Pieces.BLACK_QUEEN])
    #check if there chosen type of piece (Empty counts)
    # and can additionally check if it can be captured (then it return what it jumps over and where)
    def ahead_piece(self,posy,posx,piece:Pieces,up:bool,capture:bool)->list[list[int]]:
        odp=[]
        if up:
            if(posy==7):
                return odp
            if posy % 2 == 0:
                #left
                if posx != 0:
                    if (self.board[posy + 1][posx - 1] == piece):
                        if(not capture ):
                            odp.append([posy + 1, posx -1])
                        elif posy!=6:
                            if self.board[posy +2][posx - 1] ==Pieces.EMPTY:
                                odp.append([posy + 1, posx - 1])
                                odp.append([posy + 2, posx - 1])
                #right
                if (self.board[posy + 1][posx] == piece):
                    if (not capture):
                        odp.append([posy + 1, posx ])
                    elif posy != 6 and posx!=3:
                        if self.board[posy + 2][posx +1] == Pieces.EMPTY:
                            odp.append([posy + 1, posx])
                            odp.append([posy + 2, posx +1])

            else:
                # right
                if posx != 3:
                    if (self.board[posy + 1][posx + 1] == piece):
                        if (not capture):
                            odp.append([posy + 1, posx + 1])
                        elif posy != 6 and posx!=3:
                            if self.board[posy + 2][posx + 1] == Pieces.EMPTY:
                                odp.append([posy + 1, posx+1])
                                odp.append([posy + 2, posx + 1])
                #left
                if (self.board[posy + 1][posx] == piece):
                    if (not capture):
                        odp.append([posy + 1, posx ])
                    elif posy != 6 and posx != 0:
                        if self.board[posy + 2][posx - 1] == Pieces.EMPTY:
                            odp.append([posy + 1, posx ])
                            odp.append([posy + 2, posx - 1])
        else:
            if (posy == 0):
                return odp
            if posy % 2 == 0:
                #left
                if posx != 0:
                    if (self.board[posy - 1][posx - 1] == piece):
                        if(not capture ):
                            odp.append([posy - 1, posx -1])
                        elif posy!=1:
                            if self.board[posy -2][posx - 1] ==Pieces.EMPTY:
                                odp.append([posy - 1, posx - 1])
                                odp.append([posy - 2, posx - 1])
                #right
                if (self.board[posy - 1][posx] == piece):
                    if (not capture):
                        odp.append([posy - 1, posx ])
                    elif posy != 1 and posx!=3:
                        if self.board[posy - 2][posx +1] == Pieces.EMPTY:
                            odp.append([posy - 1, posx ])
                            odp.append([posy - 2, posx + 1])

            else:
                # right
                if posx != 3:
                    if (self.board[posy -1][posx + 1] == piece):
                        if (not capture):
                            odp.append([posy - 1, posx + 1])
                        elif posy != 1 and posx!=3:
                            if self.board[posy - 2][posx + 1] == Pieces.EMPTY:
                                odp.append([posy - 1, posx+1])
                                odp.append([posy - 2, posx + 1])
                #left
                if (self.board[posy -1][posx] == piece):
                    if (not capture):
                        odp.append([posy - 1, posx ])
                    elif posy != 1 and posx != 0:
                        if self.board[posy - 2][posx - 1] == Pieces.EMPTY:
                            odp.append([posy - 1, posx ])
                            odp.append([posy - 2, posx - 1])
        return odp

    def around_capture_pieces(self,posy,posx,player:Player)->list[list[int]]:
        odp:list[list[int]]=[]
        if(Player.BLACK==player):
            odp=self.ahead_piece(posy,posx,Pieces.WHITE,True,True)+self.ahead_piece(posy,posx,Pieces.WHITE_QUEEN,True,True)
            return odp+self.ahead_piece(posy,posx,Pieces.WHITE,False,True)+self.ahead_piece(posy,posx,Pieces.WHITE_QUEEN,False,True)
        else:
            odp = self.ahead_piece(posy, posx, Pieces.BLACK, True, True) + self.ahead_piece(posy, posx,Pieces.BLACK_QUEEN, True,True)
            return odp + self.ahead_piece(posy, posx, Pieces.BLACK, False, True) + self.ahead_piece(posy, posx,Pieces.BLACK_QUEEN,False, True)
    def forward_moves(self)->list[Move]:
        moves:list[Move]= []
        if self.player==Player.BLACK:
            # piece[0] column piece[1] row and piece[2] queen or not
            for piece in self.black_pieces:
                if piece[2]==Pieces.BLACK:
                    for place in self.ahead_piece(piece[0],piece[1],Pieces.EMPTY,True,False):
                        moves.append(Move([[piece[0], piece[1]], place]))
        else:
            # piece[0] column piece[1] row and piece[2] queen or not
            for piece in self.white_pieces:
                if piece[2]==Pieces.WHITE:
                    for place in self.ahead_piece(piece[0], piece[1], Pieces.EMPTY, False,False):
                        moves.append(Move([[piece[0], piece[1]], place]))

        return moves
    def capture_moves(self)->list[Move]:
        moves:list[Move]= []
        if self.player==Player.BLACK:
            # piece[0] column piece[1] row and piece[2] queen or not
            for piece in self.black_pieces:
                if piece[2] == Pieces.BLACK:
                    all_moves = self.around_capture_pieces(piece[0], piece[1], Player.BLACK)
                    deleted: list[list[int]] = []
                    for i in range(0, len(all_moves), 2):
                        deleted.clear()
                        # last moves
                        last = [[piece[0], piece[1]], all_moves[i + 1]]
                        # possible moves from previous moves
                        options = []
                        # all pieces that don't exist
                        deleted.append(all_moves[i])
                        # how far we are from original move
                        layer = 0
                        # to store new moves from a position
                        all_new_moves = self.around_capture_pieces(last[0][0], last[0][1], Pieces.BLACK)
                        if (len(all_new_moves) == 0):
                            moves.append(Move(last, deleted))
                        else:
                            options.append(all_new_moves)
                            while layer > -1:
                                if (len(options[layer]) == 0):
                                    layer -= 1
                                    options.pop()
                                elif (deleted.count(options[layer][-2]) == 0):
                                    last.append(options[layer][-1])
                                    deleted.append(options[layer][-2])
                                    # deletes for deleted
                                    all_new_moves = [x for x in
                                                     self.around_capture_pieces(last[-1][0], last[-1][1], Pieces.BLACK)
                                                     if x not in deleted]
                                    if (len(all_new_moves) == 0):
                                        moves.append(Move(last, deleted))
                                        last.pop()
                                        deleted.pop()
                                        options[layer].pop()
                                        options[layer].pop()
                                    else:
                                        options.append(all_new_moves)
                                        layer += 1
                                else:
                                    options[layer].pop()
                                    options[layer].pop()
        else:
            # piece[0] column piece[1] row and piece[2] queen or not
            for piece in self.white_pieces:
                if piece[2]==Pieces.WHITE:
                    all_moves=self.around_capture_pieces(piece[0],piece[1],Player.WHITE)
                    deleted:list[list[int]]=[]
                    for i in range(0,len(all_moves),2):
                        deleted.clear()
                        #last moves
                        last=[[piece[0], piece[1]],all_moves[i+1]]
                        #possible moves from previous moves
                        options=[]
                        #all pieces that don't exist
                        deleted.append(all_moves[i])
                        #how far we are from original move
                        layer=0
                        #to store new moves from a position
                        all_new_moves = self.around_capture_pieces(last[0][0], last[0][1], Pieces.WHITE)
                        if(len(all_new_moves)==0):
                            moves.append(Move(last,deleted))
                        else:
                            options.append(all_new_moves)
                            while layer>-1:
                                if(len(options[layer])==0):
                                    layer-=1
                                    options.pop()
                                if(deleted.count(options[layer][-2])==0):
                                    last.append(options[layer][-1])
                                    deleted.append(options[layer][-2])
                                    #deletes for deleted
                                    all_new_moves = [x for x in self.around_capture_pieces(last[-1][0], last[-1][1], Pieces.WHITE) if x not in deleted]
                                    if(len(all_new_moves)==0):
                                        moves.append(Move(last,deleted))
                                        last.pop()
                                        deleted.pop()
                                        options[layer].pop()
                                        options[layer].pop()
                                    else:
                                        options.append(all_new_moves)
                                        layer+=1
                                else:
                                    options[layer].pop()
                                    options[layer].pop()

        return moves




b=Board(Player.BLACK)
b.board[3][2]=Pieces.WHITE
b.color_pieces()
b.print_board()
a=b.capture_moves()
print(1)