from enum import Enum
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

    def __init__(self,board:list[list[Pieces]],player:Player):
        # POPRAWKA: przeniesiono listy z poziomu klasy do __init__ (jako atrybuty self.),
        # żeby każda nowa plansza miała własne, niezależne listy w pamięci.
        self.board: list[list[Pieces]] = []
        self.player: Player = player
        self.white_pieces: list[list[int]] = []  # column row type of piece
        self.white_queens: list[list[int]] = []
        self.black_pieces: list[list[int]] = []
        self.black_queens: list[list[int]] = []

        if board == []:
            self.base_board()
        else:
            self.board = [row[:] for row in board]
        self.color_pieces()

    def return_board(self)->list[list[Pieces]]:
        return self.board

    def return_player(self)->Player:
        return self.player

    def print_board(self,player:Player)->None:
        if(player==Player.WHITE):
            for i in range(8):
                _str=str(i)

                for piece in self.board[i]:
                    if (i % 2 == 1):
                        _str+=" o"
                    match piece:
                        case Pieces.WHITE:
                            _str+=" w"
                        case Pieces.BLACK:
                            _str+=" b"
                        case Pieces.EMPTY:
                            _str+=" o"
                        case Pieces.BLACK_QUEEN:
                            _str+=" B"
                        case Pieces.WHITE_QUEEN:
                            _str+=" W"
                    if (i % 2 == 0):
                        _str+=" o"
                print(_str)
                print()
        else:
            for i in range(8):
                _str=str(8-i-1)

                for piece in self.board[8-i-1]:
                    if (i % 2 == 0):
                        _str+=" o"
                    match piece:
                        case Pieces.WHITE:
                            _str+=" w"
                        case Pieces.BLACK:
                            _str+=" b"
                        case Pieces.EMPTY:
                            _str+=" o"
                        case Pieces.BLACK_QUEEN:
                            _str+=" B"
                        case Pieces.WHITE_QUEEN:
                            _str+=" W"
                    if (i % 2 == 1):
                        _str+=" o"
                print(_str)
                print()

        _str = " "
        for i in range(8):
            _str += f' {int((i - i % 2) / 2)}'
        print(_str)
    def base_board(self):
        self.board.clear()
        for i in range(3):
            self.board.append([Pieces.BLACK, Pieces.BLACK, Pieces.BLACK, Pieces.BLACK])
        for i in range(2):
            self.board.append([Pieces.EMPTY,Pieces.EMPTY,Pieces.EMPTY,Pieces.EMPTY])
        for i in range(3):
            self.board.append([Pieces.WHITE,Pieces.WHITE,Pieces.WHITE,Pieces.WHITE])

    def color_pieces(self)->None:
        self.white_pieces.clear()
        self.black_pieces.clear()
        self.white_queens.clear()
        self.black_queens.clear()
        for y in range(8):
            for x in range(4):
                if(self.board[y][x]==Pieces.WHITE):
                    self.white_pieces.append([y,x])
                elif(self.board[y][x]==Pieces.BLACK):
                    self.black_pieces.append([y, x])
                elif(self.board[y][x]==Pieces.WHITE_QUEEN):
                    self.white_queens.append([y, x])
                elif(self.board[y][x]==Pieces.BLACK_QUEEN):
                    self.black_queens.append([y, x])
    #check if there chosen type of piece (Empty counts)then
    # and can additionally check if it can be captured ( it return what it jumps over and where)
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
                for place in self.ahead_piece(piece[0],piece[1],Pieces.EMPTY,True,False):
                    moves.append(Move([[piece[0], piece[1]], place],[]))
        else:
            # piece[0] column piece[1] row and piece[2] queen or not
            for piece in self.white_pieces:
                for place in self.ahead_piece(piece[0], piece[1], Pieces.EMPTY, False,False):
                    moves.append(Move([[piece[0], piece[1]], place],[]))

        return moves

    def capture_moves(self)->list[Move]:
        moves:list[Move]= []
        my_player = self.player
        pieces_to_check = []
        if my_player == Player.BLACK:
            pieces_to_check = self.black_pieces
        else:
            pieces_to_check = self.white_pieces
        # piece[0] column piece[1] row and piece[2] queen or not
        for piece in pieces_to_check:
            all_moves = self.around_capture_pieces(piece[0], piece[1],my_player)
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
                all_new_moves = self.around_capture_pieces(last[-1][0], last[-1][1], my_player)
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
                            all_new_moves=self.around_capture_pieces(last[-1][0], last[-1][1], my_player)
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
            # this part is for captures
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
                copy_x +=1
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
            #this part is for captures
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
                                copy_x  += 1
                            copy_y += y_change
                        else:
                            go_on = False
        return odp

    def queen_moves(self,capture:bool)->list[Move]:
        moves=[]
        my_player = self.player
        pieces_to_check=[]
        my_piece=Pieces.EMPTY
        if my_player==Player.BLACK:
            pieces_to_check=self.black_queens
            my_piece=Pieces.BLACK_QUEEN
        else:
            pieces_to_check = self.white_queens
            my_piece = Pieces.WHITE_QUEEN
        for piece in pieces_to_check:
            self.board[piece[0]][piece[1]]=Pieces.EMPTY
            temp=self.around_queen_moves(piece[0], piece[1], my_player)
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
                all_new_moves = self.around_queen_moves(last[-1][0], last[-1][1], my_player)[1]
                i = 0
                while (i < len(all_new_moves)):
                    if (deleted.count(all_new_moves[i]) != 0):
                        all_new_moves.remove(all_new_moves[i])
                        all_new_moves.remove(all_new_moves[i])
                        i -= 2
                    i += 2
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

                            all_new_moves = self.around_queen_moves(last[-1][0], last[-1][1],my_player)[1]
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
            self.board[piece[0]][piece[1]] = my_piece
        return moves

    def all_moves(self):
        odp=self.queen_moves(False)
        if(len(odp) == 0):
            odp = self.capture_moves()
            if (len(odp) == 0):
                odp = self.forward_moves()
        elif(len(odp[0].all_rid) == 0):
            temp = self.capture_moves()
            if(len(temp) == 0):
                odp.extend(self.forward_moves())
            else:
                odp=temp
        else:
            odp.extend(self.capture_moves())
        return odp

    def make_queens(self):
        if(self.player==Player.BLACK):
            for i in range(4):
                if(self.board[7][i]==Pieces.BLACK):
                    self.board[7][i]=Pieces.BLACK_QUEEN
                    self.black_queens.append([7, i])
        else:
            for i in range(4):
                if(self.board[0][i]==Pieces.WHITE):
                    self.board[0][i]=Pieces.WHITE_QUEEN
                    self.white_queens.append([0,i])

    def make_move(self,move:Move):
        for pos in move.all_rid:
            if self.player==Player.BLACK:
                if(self.board[pos[0]][pos[1]]==Pieces.WHITE):
                    self.white_pieces.remove(pos)
                else:
                    self.white_queens.remove(pos)

            else:
                if (self.board[pos[0]][pos[1]] == Pieces.BLACK):
                    self.black_pieces.remove(pos)
                else:
                    self.black_queens.remove(pos)
            self.board[pos[0]][pos[1]]=Pieces.EMPTY
        temp_piece=self.board[move.all_pos[0][0]][move.all_pos[0][1]]
        self.board[move.all_pos[0][0]][move.all_pos[0][1]]=Pieces.EMPTY
        self.board[move.all_pos[-1][0]][move.all_pos[-1][1]] = temp_piece
        if self.player==Player.BLACK:
            self.player=Player.WHITE
            if(temp_piece==Pieces.BLACK):
                if move.all_pos[-1][0]==7:
                    self.black_pieces.remove(move.all_pos[0])
                    self.black_queens.append(move.all_pos[-1])
                    self.board[move.all_pos[-1][0]][move.all_pos[-1][1]] = Pieces.BLACK_QUEEN
                else:
                    self.black_pieces.remove(move.all_pos[0])
                    self.black_pieces.append(move.all_pos[-1])
            else:
                self.black_queens.remove(move.all_pos[0])
                self.black_queens.append(move.all_pos[-1])
        else:
            self.player=Player.BLACK

            if(temp_piece==Pieces.WHITE):
                if move.all_pos[-1][0]==0:
                    self.white_pieces.remove(move.all_pos[0])
                    self.white_queens.append(move.all_pos[-1])
                    self.board[move.all_pos[-1][0]][move.all_pos[-1][1]] = Pieces.WHITE_QUEEN
                else:
                    self.white_pieces.remove(move.all_pos[0])
                    self.white_pieces.append(move.all_pos[-1])
            else:
                self.white_queens.remove(move.all_pos[0])
                self.white_queens.append(move.all_pos[-1])


    def print_avaible_moves(self):
        temp=self.all_moves()
        print("All avaible moves:")
        i=1
        for move in temp:
            print(str(i) + ":" + str(move.all_pos))
            i+=1

# POPRAWKA: dodano brakujące podwójne podkreślniki (__name__ i "__main__").
# Wcześniej było: if name=="main": przez co blok testowy uruchamiał się także przy imporcie pliku.
if __name__=="__main__":
    b=Board([],Player.BLACK)
    go_on=True
    while(go_on):
        b.print_board(Player.BLACK)
        b.print_avaible_moves()
        temp=b.all_moves()
        if(len(temp) == 0):
            if(b.player==Player.BLACK):
                print("White won")
            else:
                print("Black won")
            go_on=False
        else:
            chosen=int(input("Choose your move:"))
            if chosen<=len(temp):
                b.make_move(temp[chosen-1])
