import numpy as np
from enum import Enum

from numpy.ma.core import around


#first are rows then collums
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
        if(self.player==Player.WHITE):
            for i in range(8):
                _str=str(i)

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
        else:
            for i in range(8):
                _str=str(8-i-1)

                for piece in self.board[8-i-1]:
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
            self.board.append([Pieces.WHITE,Pieces.EMPTY,Pieces.EMPTY,Pieces.EMPTY])
        for i in range(3):
            self.board.append([Pieces.WHITE,Pieces.WHITE,Pieces.WHITE,Pieces.WHITE])

    def color_pieces(self)->None:
        self.white_pieces.clear()
        self.black_pieces.clear()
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
                        all_new_moves = self.around_capture_pieces(last[-1][0], last[-1][1], Player.BLACK)
                        if (len(all_new_moves) == 0):
                            moves.append(Move(last.copy(), deleted.copy()))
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
                                    all_new_moves=self.around_capture_pieces(last[-1][0], last[-1][1], Player.BLACK)
                                    i=0
                                    while(i<len(all_new_moves)):
                                        if(deleted.count(all_new_moves[i]) != 0):
                                            all_new_moves.remove(all_new_moves[i])
                                            all_new_moves.remove(all_new_moves[i])
                                            i-=2
                                        i+=2
                                    if (len(all_new_moves) == 0):
                                        moves.append(Move(last.copy(), deleted.copy()))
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
                        all_new_moves = self.around_capture_pieces(last[-1][0], last[-1][1], Player.WHITE)
                        if(len(all_new_moves)==0):
                            moves.append(Move(last.copy(),deleted.copy()))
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

                                    all_new_moves=self.around_capture_pieces(last[-1][0], last[-1][1], Player.WHITE)
                                    i=0
                                    while(i<len(all_new_moves)):
                                        if(deleted.count(all_new_moves[i]) != 0):
                                            all_new_moves.remove(all_new_moves[i])
                                            all_new_moves.remove(all_new_moves[i])
                                            i-=2
                                        i+=2
                                    if(len(all_new_moves)==0):
                                        moves.append(Move(last.copy(),deleted.copy()))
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

    def around_queen_moves(self,posy,posx,player:Player)->list[list[list[int]]]:
        odp:list[list[list[int]]]=[[],[]]
        piece_check=[]
        if(player==Player.BLACK):
            piece_check=[Pieces.WHITE,Pieces.WHITE_QUEEN]
        else:
            piece_check=[Pieces.BLACK,Pieces.BLACK_QUEEN]
        for y_change in [-1,1]:
            #left
            copy_x = posx
            if posy%2==0:
                copy_x = posx-1
            copy_y = posy+y_change
            go_on=True

            while copy_x >= 0 and copy_y >= 0 and copy_x <4 and copy_y <8 and go_on :
                if(self.board[copy_y][copy_x]==Pieces.EMPTY):
                    odp[0].append([copy_y, copy_x])
                    if copy_y% 2 == 0:
                        copy_x -= 1
                    copy_y +=y_change
                else:
                    go_on=False
            over_x=copy_x
            over_y=copy_y
            go_on = True
            if copy_x >= 0 and copy_y >= 0 and copy_x <4 and copy_y <8:
                if (self.board[copy_y][copy_x] in piece_check ):
                    if copy_y % 2 == 0:
                        copy_x -= 1
                    copy_y += y_change
                    while copy_x >= 0 and copy_y >= 0 and copy_x < 4 and copy_y < 8 and go_on:
                        if (self.board[copy_y][copy_x] == Pieces.EMPTY):
                            odp[1].append([over_y,over_x])
                            odp[1].append([copy_y, copy_x])
                            if copy_y% 2 == 0:
                                copy_x -= 1
                            copy_y += y_change
                        else:
                            go_on = False

            #right
            copy_x = posx
            if posy%2==1:
                copy_x = posx+1
            copy_y = posy+y_change
            go_on=True

            while copy_x >= 0 and copy_y >= 0 and copy_x <4 and copy_y <8 and go_on :
                if(self.board[copy_y][copy_x]==Pieces.EMPTY):
                    odp[0].append([copy_y, copy_x])
                    if copy_y % 2 == 1:
                        copy_x += 1
                    copy_y +=y_change
                else:
                    go_on=False
            over_x = copy_x
            over_y = copy_y
            go_on = True
            if copy_x >= 0 and copy_y >= 0 and copy_x <4 and copy_y <8:
                if (self.board[copy_y][copy_x] in piece_check ):
                    if copy_y % 2 == 1:
                        copy_x  += 1
                    copy_y += y_change
                    while copy_x >= 0 and copy_y >= 0 and copy_x < 4 and copy_y < 8 and go_on:
                        if (self.board[copy_y][copy_x] == Pieces.EMPTY):
                            odp[1].append([over_y, over_x])
                            odp[1].append([copy_y, copy_x])
                            if copy_y % 2 == 1:
                                copy_x = posx + 1
                            copy_y += y_change
                        else:
                            go_on = False
        return odp

    def queen_moves(self,capture:bool)->list[Move]:
        moves=[]
        if self.player==Player.BLACK:
            for piece in self.black_pieces:
                if piece[2]==Pieces.BLACK_QUEEN:
                    self.board[piece[0]][piece[1]]=Pieces.EMPTY
                    temp=self.around_queen_moves(piece[0], piece[1], Player.BLACK)
                    all_moves = temp[1]
                    deleted: list[list[int]] = []
                    if not capture:
                        for pos in temp[0]:
                            moves.append(Move([[piece[0],piece[1]],pos],[]))
                    for i in range(0, len(all_moves), 2):
                        if not capture:
                            capture = True
                            moves.clear()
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
                        all_new_moves = self.around_queen_moves(last[-1][0], last[-1][1], Player.BLACK)[1]
                        if (len(all_new_moves) == 0):

                            moves.append(Move(last.copy(), deleted.copy()))
                        else:
                            options.append(all_new_moves)
                            while layer > -1:
                                if (len(options[layer]) == 0):
                                    layer -= 1
                                    options.pop()
                                if (deleted.count(options[layer][-2]) == 0):
                                    last.append(options[layer][-1])
                                    deleted.append(options[layer][-2])
                                    # deletes for deleted

                                    all_new_moves = self.around_queen_moves(last[-1][0], last[-1][1],Player.BLACK)[1]
                                    i = 0
                                    while (i < len(all_new_moves)):
                                        if (deleted.count(all_new_moves[i]) != 0):
                                            all_new_moves.remove(all_new_moves[i])
                                            all_new_moves.remove(all_new_moves[i])
                                            i -= 2
                                        i += 2
                                    if (len(all_new_moves) == 0):
                                        moves.append(Move(last.copy(), deleted.copy()))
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
                                    if (len(options[layer]) == 0):
                                        layer -= 1
                                        options.pop()
                    self.board[piece[0]][piece[1]] = Pieces.BLACK_QUEEN
        else:
            for piece in self.black_pieces:
                if piece[2]==Pieces.WHITE_QUEEN:
                    self.board[piece[0]][piece[1]]=Pieces.EMPTY
                    all_moves = self.around_queen_moves(piece[0], piece[1], Player.WHITE)[1]
                    deleted: list[list[int]] = []
                    temp = self.around_queen_moves(piece[0], piece[1], Player.WHITE)
                    all_moves = temp[1]
                    deleted: list[list[int]] = []
                    if not capture:
                        for pos in temp[0]:
                            moves.append(Move([[piece[0], piece[1]], pos], []))
                    for i in range(0, len(all_moves), 2):
                        if not capture:
                            capture = True
                            moves.clear()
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
                        all_new_moves = self.around_queen_moves(last[-1][0], last[-1][1], Player.WHITE)[1]
                        if (len(all_new_moves) == 0):
                            moves.append(Move(last.copy(), deleted.copy()))
                        else:
                            options.append(all_new_moves)
                            while layer > -1:
                                if (len(options[layer]) == 0):
                                    layer -= 1
                                    options.pop()
                                if (deleted.count(options[layer][-2]) == 0):
                                    last.append(options[layer][-1])
                                    deleted.append(options[layer][-2])
                                    # deletes for deleted

                                    all_new_moves = self.around_queen_moves(last[-1][0], last[-1][1],
                                                                            Player.WHITE)[1]
                                    i = 0
                                    while (i < len(all_new_moves)):
                                        if (deleted.count(all_new_moves[i]) != 0):
                                            all_new_moves.remove(all_new_moves[i])
                                            all_new_moves.remove(all_new_moves[i])
                                            i -= 2
                                        i += 2
                                    if (len(all_new_moves) == 0):
                                        moves.append(Move(last.copy(), deleted.copy()))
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
                                    if (len(options[layer]) == 0):
                                        layer -= 1
                                        options.pop()
                    self.board[piece[0]][piece[1]] = Pieces.WHITE_QUEEN
        return moves
b=Board(Player.BLACK)
b.board[2][0]=Pieces.BLACK_QUEEN
b.board[3][2]=Pieces.WHITE
b.board[6][2]=Pieces.EMPTY
b.board[2][2]=Pieces.EMPTY
b.color_pieces()
b.print_board()
a=b.queen_moves(False)
print(1)