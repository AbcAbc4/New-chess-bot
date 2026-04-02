import random

chess_board = [0 for i in range(64)]
white_k_moved = False
black_k_moved = False
short_castle = [True, True]#black, whitno por
long_castle = [True, True]
white_pieces = set("RNBKQP")
black_pieces = set("rnbkqp")
PST = {1: [0,  0,  0,  0,  0,  0,  0,  0, 50, 50, 50, 50, 50, 50, 50, 50, 0, 10, 20, 30, 30, 20, 10, 10, 5,  5, 10, 25, 25, 10,  5,  5, 0,  0,  0, 20, 20,  0,  0,  0, 5, -5,-10,  0,  0,-10, -5,  5, 5, 10, 10, -20, -20, 10, 10,  5, 0,  0,  0,  0,  0,  0,  0,  0], 2: [-50,-40,-30,-30,-30,-30,-40,-50, -40,-20,  0,  0,  0,  0,-20,-40, -30,  0, 10, 15, 15, 10,  0,-30, -30,  5, 15, 20, 20, 15,  5,-30, -30,  0, 15, 20, 20, 15,  0,-30, -30,  5, 10, 15, 15, 10,  5,-30, -40,-20,  0,  5,  5,  0,-20,-40, -50,-40,-30,-30,-30,-30,-40,-50], 3: [-20,-10,-10,-10,-10,-10,-10,-20, -10,  0,  0,  0,  0,  0,  0,-10, -10,  0,  5, 10, 10,  5,  0,-10, -10,  5,  5, 10, 10,  5,  5,-10, -10,  0, 10, 10, 10, 10,  0,-10, -10, 10, 10, 10, 10, 10, 10,-10, -10,  5,  0,  0,  0,  0,  5,-10, -20,-10,-10,-10,-10,-10,-10,-20], "k norm": [-30,-40,-40,-50,-50,-40,-40,-30, -30,-40,-40,-50,-50,-40,-40,-30, -30,-40,-40,-50,-50,-40,-40,-30, -30,-40,-40,-50,-50,-40,-40,-30, -20,-30,-30,-40,-40,-30,-30,-20, -10,-20,-20,-20,-20,-20,-20,-10, 20, 20,  0,  0,  0,  0, 20, 20, 20, 30, 10,  0,  0, 10, 30, 20], "k end": [-50,-40,-30,-20,-20,-30,-40,-50, -30,-20,-10,  0,  0,-10,-20,-30, -30,-10, 20, 30, 30, 20,-10,-30, -30,-10, 30, 40, 40, 30,-10,-30, -30,-10, 30, 40, 40, 30,-10,-30, -30,-10, 20, 30, 30, 20,-10,-30, -30,-30,  0,  0,  0,  0,-30,-30, -50,-30,-30,-30,-30,-30,-30,-50], 5: [-20,-10,-10, -5, -5,-10,-10,-20, -10,  0,  0,  0,  0,  0,  0,-10, -10,  0,  5,  5,  5,  5,  0,-10, -5,  0,  5,  5,  5,  5,  0, -5, 0,  0,  5,  5,  5,  5,  0, -5, -10,  5,  5,  5,  5,  5,  0,-10, -10,  0,  5,  0,  0,  0,  0,-10, -20,-10,-10, -5, -5,-10,-10,-20], 4: [0,  0,  0,  5,  5,  0,  0,  0, 5, 10, 10, 10, 10, 10, 10,  5, -5,  0,  0,  0,  0,  0,  0, -5, -5,  0,  0,  0,  0,  0,  0, -5,  -5,  0,  0,  0,  0,  0,  0, -5, -5,  0,  0,  0,  0,  0,  0, -5, -5,  0,  0,  0,  0,  0,  0, -5, 0,  0,  0,  5,  5,  0,  0,  0]}
piece_index = {"Z": 0, "P": 1, "N": 2, "B": 3, "R": 4, "Q": 5, "K": 6, "p": -1, "n": -2, "b": -3, "r": -4, "q": -5, "k": -6}
index_to_piece = {0: "Z", 1: "P", 2: "N", 3: "B", 4: "R", 5: "Q", 6: "K", -1: "p", -2: "n", -3: "b", -4: "r", -5: "q", -6: "k"}
legal_moves = []
import time
starting_position = input("select input: ")
counter = 0
if starting_position == "":
  starting_position = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR"
for x in starting_position:
  
  if x == "/":
    continue
  try:
    int(x)
  except:
    
    chess_board[counter] = piece_index[x]
    counter += 1
  else:
    print(f"number{x}")
    for i in range(int(x)):
     
      chess_board[counter] = 0
      counter += 1

files = [n % 8 for n in range(64)]
ranks = [n // 8 for n in range(64)]
def display_chessboard():
  for i in range(0,64,8):
    print([index_to_piece[piece] for piece in chess_board[i:i+8]])
display_chessboard()
def get_index(coordinates):
  columns = {"a": 0, "b": 1, "c": 2, "d": 3, "e": 4, "f": 5, "g": 6, "h": 7}
  index = -columns[coordinates[0]] + 8 * (int(coordinates[1])) 
  
  return index


def on_board(x, y):
  return 0 <= x <= 7 and 0 <= y <= 7
  #(displacement, file, rank)
piece_changes = {
    "pawn": ((-9, -1, -1), (-7, 1, -1)),"rook": ([(-8 * n, 0, -n) for n in range(1, 8)], [(8 * n, 0, n) for n in range(1, 8)], [(n, n, 0) for n in range(1, 8)], [(-n, -n, 0) for n in range(1, 8)]) , "bishop": ([(9 * i, i, i) for i in range(1, 8)], [[-9 * i, -i, -i] for i in range(1, 8)], [(7 * i, -i, i) for i in range(1, 8)], [[-7 * i, i, -i] for i in range(1, 8)]) ,"knight": ((-10, -2, -1), (-17, -1, -2), (-15, 1, -2), (-6, 2, -1), (10, 2, 1), (17, 1, 2), (15, -1, 2), (6, -2, 1)) ,"king": ((-1, -1, 0), (-8, 0, -1), (7, -1, 1), (-9, -1, -1),(1, 1, 0), (8, 0, 1), (-7, 1, -1), (9, 1, 1))
  }
def check_checks(White_turn, board, king_position):
  
  multiplier = -1
  if not White_turn:
    multiplier = 1
  enemy_1 = 1 * multiplier
  enemy_2 = 2 * multiplier
  enemy_3 = 3 * multiplier
  enemy_4 = 4 * multiplier
  enemy_5 = 5 * multiplier
  enemy_6 = 6 * multiplier
  file = king_position % 8
  rank = king_position // 8
  knight_moves = piece_changes["knight"]
  for x in knight_moves:
    if on_board(file + x[1], rank + x[2]):
      if board[king_position + x[0]] == enemy_2:
        return True
  for x in piece_changes["king"]:
    if on_board(file + x[1], rank + x[2]):
      
      if board[king_position + x[0]] == enemy_6:
        return True
  pawn_moves = piece_changes["pawn"]
  for x in pawn_moves:
    if on_board(file + (x[1] * -multiplier), rank + (x[2] * -multiplier)):
      if board[king_position + (x[0] * -multiplier)] == enemy_1:
        return True
  #rook / queen moves
  for line in piece_changes["rook"]:
          
        for i in line:
          target_s = king_position + i[0]
          target_file = file + i[1]
          target_rank = rank + i[2]
          if 0 <= target_file <= 7 and 0 <= target_rank <= 7:
            if board[target_s] == enemy_4 or board[target_s] == enemy_5:
              return True
            elif board[target_s] == 0:
              continue
            
          break
  #bishop / queen  
  for line in piece_changes["bishop"]:
          
        for i in line:
          target_s = king_position + i[0]
          target_file = file + i[1]
          target_rank = rank + i[2]
          if 0 <= target_file <= 7 and 0 <= target_rank <= 7:
            if board[target_s] == enemy_3 or board[target_s] == enemy_5:
              return True
            elif board[target_s]  == 0:
              continue
            
          break  
  return False


def enumerate_chessboard(chess_board):
  board = []
  for x in chessboard:
    if x == "Z":
      board.append(0)
def calculate_legal_moves(chess_board, White_turn, white_k_moved, black_k_moved):
  Is_rook_a1 = False
  Is_rook_a8 = False
  Is_rook_h1 = False
  Is_rook_h8 = False
  if chess_board[4] != -6:
    black_k_moved = True
  if chess_board[60] != 6:
    white_k_moved = True
 
  board = chess_board
  if long_castle[0] == True:
    if chess_board[0] != -4 or chess_board[2] != 0 or chess_board[1] != 0 or chess_board[3] != 0 or black_k_moved == True or check_checks(False, board, 1) != False or check_checks(False, board, 2) != False:
      long_castle[0] = False
  if short_castle[1] == True:
    if chess_board[7] != -4 or chess_board[5] != 0 or chess_board[6] != 0 or black_k_moved == True or check_checks(False, board, 5) != False or check_checks(False, board, 6) != False:
      short_castle[0] = False
  if long_castle[1] == True:
    if board[56] != 4 or chess_board[57] != 0 or chess_board[58] != 0 or chess_board[59] != 0 or white_k_moved == True or check_checks(True, board, 57) != False or check_checks(True, board, 58) != False:
      long_castle[1] = False
  if short_castle[1] == True:
    if chess_board[63] != 4 or chess_board[61] != 0 or chess_board[62] != 0 or white_k_moved == True or check_checks(True, board, 61) != False or check_checks(True, board, 62) != False:
      short_castle[1] = False
  
  

  start = time.perf_counter()

  index = 0
  legal_moves = []
  w_pieces = white_pieces
  b_pieces = black_pieces

  for index, piece in enumerate(board):
    if piece == 0 :
      continue
    if White_turn and piece < 0: 
      continue
    if not White_turn and piece > 0:
      continue
    file = files[index]
    rank = ranks[index]

    x = 0
    if White_turn == True:
      if piece == 4:
    

        for line in piece_changes["rook"]:
          if index == 56:
            Is_rook_a1 = True
          if index == 63:
            Is_rook_a8 = True
          for i in line:
            target_s = index + i[0]
            target_file = file + i[1]
            target_rank = rank + i[2]
            if 0 <= target_file <= 7 and 0 <= target_rank <= 7:
              if board[target_s] == 0:
                legal_moves.append((index, target_s))
                continue
              else:
                if board[target_s] < 0:
                  legal_moves.append((index, target_s))
            break


        
      elif piece == 3:
        for diagonal in piece_changes["bishop"]:
          
          for i in diagonal:
            
            if 0 <= file + i[1] <= 7 and 0 <= rank + i[2] <= 7:
              if board[index + i[0]] == 0:
                legal_moves.append((index, index + i[0]))
                continue
              else:
                if board[index + i[0]] < 0:
                  legal_moves.append((index, index + i[0]))
            break
              
      elif piece == 1:
        if board[index - 8] == 0:
          legal_moves.append((index, index - 8))
          if rank == 6 and board[index - 16] == 0:
            legal_moves.append((index, index - 16))
        if board[index - 7] < 0:
          legal_moves.append((index, index - 7))
        if board[index - 9] < 0:
          legal_moves.append((index, index - 9))
      elif piece == 5:
        for diagonal in piece_changes["bishop"]:
          
          for i in diagonal:
            if 0 <= file + i[1] <= 7 and 0 <= rank + i[2] <= 7:
              if board[index + i[0]] == 0:
                legal_moves.append((index, index + i[0]))
                continue
              else:
                if board[index + i[0]] < 0:
                  legal_moves.append((index, index + i[0]))
            break

        for line in piece_changes["rook"]:
          
          for i in line:
            
            if 0 <= file + i[1] <= 7 and 0 <= rank + i[2] <= 7:
              if board[index + i[0]] == 0:
                legal_moves.append((index, index + i[0]))
                continue
              else:
                if board[index + i[0]] < 0:
                  legal_moves.append((index, index + i[0]))
            break
      elif piece == 2:
        for i in piece_changes["knight"]:
          if 0 <= file + i[1] <= 7 and 0 <= rank + i[2] <= 7:
            if board[index + i[0]] == 0:
              legal_moves.append((index, index + i[0]))
              continue
            else:
              if board[index + i[0]] < 0:
                legal_moves.append((index, index + i[0]))
      elif piece == 6:
        if long_castle[1] == True:
          legal_moves.append((62, 58))
        if short_castle[1] == True:
          legal_moves.append((62, 63))

        for i in piece_changes["king"]:
          king_position = index
          
          if 0 <= file + i[1] <= 7 and 0 <= rank + i[2] <= 7:
            if board[index + i[0]] == 0:
              legal_moves.append((index, index + i[0]))
              continue
            else:
              if board[index + i[0]] < 0:
                legal_moves.append((index, index + i[0]))
            break      
    else: 
      if piece == -4: 
        if index == 0:
          Is_rook_h1 = True
        if index == 7:
          Is_rook_h8 = True 
        for line in piece_changes["rook"]:
          
          for i in line:
            target_s = index + i[0]
            target_file = file + i[1]
            target_rank = rank + i[2]
            if 0 <= target_file <= 7 and 0 <= target_rank <= 7:
              if board[target_s] == 0:
                legal_moves.append((index, target_s))
                continue
              else:
                if board[target_s] > 0:
                  legal_moves.append((index, target_s))
            break


        
      elif piece == -3:
        for diagonal in piece_changes["bishop"]:
          
          for i in diagonal:
            
            if 0 <= file + i[1] <= 7 and 0 <= rank + i[2] <= 7:
              if board[index + i[0]] == 0:
                legal_moves.append((index, index + i[0]))
                continue
              else:
                if board[index + i[0]] > 0:
                  legal_moves.append((index, index + i[0]))
            break
              
      elif piece == -1:
        if board[index + 8] == 0:
          legal_moves.append((index, index + 8))
          if rank == 1 and board[index + 16] == 0:
            legal_moves.append((index, index + 16))
        if board[index + 7] > 0:
          legal_moves.append((index, index + 7))
        if board[index + 9] > 0:
          legal_moves.append((index, index + 9))
      elif piece == -5:
        for diagonal in piece_changes["bishop"]:
          
          for i in diagonal:
            if 0 <= file + i[1] <= 7 and 0 <= rank + i[2] <= 7:
              if board[index + i[0]] == 0:
                legal_moves.append((index, index + i[0]))
                continue
              else:
                if board[index + i[0]] > 0:
                  legal_moves.append((index, index + i[0]))
            break

        for line in piece_changes["rook"]:
          
          for i in line:
            
            if 0 <= file + i[1] <= 7 and 0 <= rank + i[2] <= 7:
              if board[index + i[0]] == 0:
                legal_moves.append((index, index + i[0]))
                continue
              else:
                if board[index + i[0]] > 0:
                  legal_moves.append((index, index + i[0]))
            break
      elif piece == -2:
        for i in piece_changes["knight"]:
          if 0 <= file + i[1] <= 7 and 0 <= rank + i[2] <= 7:
            if board[index + i[0]] == 0:
              legal_moves.append((index, index + i[0]))
              continue
            else:
              if board[index + i[0]] > 0:
                legal_moves.append((index, index + i[0]))
      elif piece == -6:
        if long_castle[0] == True:
          legal_moves.append((4, 2))
        if short_castle[1] == True:
          legal_moves.append((4, 6))
        for i in piece_changes["king"]:
          king_position = index
          if 0 <= file + i[1] <= 7 and 0 <= rank + i[2] <= 7:
            if board[index + i[0]] == 0:
              legal_moves.append((index, index + i[0]))
              continue
            else:
              if board[index + i[0]] > 0:
                legal_moves.append((index, index + i[0]))
            break 

  final_legal_moves = []
  for i, p in enumerate(board):
    if White_turn and p == 6:
      king_position = i
      break
    if not White_turn and p == -6:
      king_position = i
      break 
  for move in legal_moves:
    fiction_board = board[:]
    if move == (60, 62) and short_castle[1] == True:
      fiction_board[60] = 0
      fiction_board[62] = 6
      fiction_board[61] = 4
      fiction_board[63] = 0
    elif move == (60, 58) and long_castle[1] == True:
      fiction_board[60] = 0
      fiction_board[58] = 6
      fiction_board[59] = 4
      fiction_board[56] = 0
    elif move == (4, 6) and short_castle[0] == True:
      fiction_board[4] = 0
      fiction_board[6] = -6
      fiction_board[5] = -4
      fiction_board[7] = 0
    elif move == (4, 2) and long_castle[0] == True:
      fiction_board[4] = 0
      fiction_board[2] = -6
      fiction_board[3] = -4
      fiction_board[0] = 0  
    else:
      fiction_board[move[1]] = fiction_board[move[0]]
    

      fiction_board[move[0]] = 0
  
    if abs(board[move[0]]) == 6:
     new_king_position = move[1]
    else:
      new_king_position = king_position

    is_check = check_checks(White_turn, fiction_board, new_king_position)
    if not is_check:
      final_legal_moves.append(move)
  
  
  return final_legal_moves

  
def pre_sort_moves(moves, chess_board):
  
  for move in moves:
    score = 0
    
def evaluate_position(chess_board, White_Turn, White_k_moved, Black_k_moved, short_cast, long_cast):
  evaluation = 0
  piece_values = {0:0, 1: 1, 2: 3, 3: 3, 4: 5, 5: 9, -1: -1, -2: -3, -4: -5, -3: -3, -5: -9, 6: 9999999, -6: -9999999}
  i = 0
  index_black_k = 0
  index_white_k = 0
  number_of_pieces = 0
  for piece in chess_board: #normal piece values and positional values except for king
    evaluation += piece_values[piece]
    if piece == 6:
      index_white_k = i
    elif piece == -6:
      index_black_k = i
    elif piece > 0:
      evaluation += PST[piece][i] / 100
      number_of_pieces += 1
    elif piece < 0:
      evaluation -= PST[-1 * piece][63 - i] / 100
      number_of_pieces += 1
    i += 1
    
  #added value for kings k norm, k end
  if number_of_pieces <= 10:
    evaluation += PST["k end"][index_white_k] / 100 - PST["k end"][63 - index_black_k] / 100
  else:
    evaluation += PST["k norm"][index_white_k] / 100 - PST["k norm"] [63 - index_black_k] / 100
  return evaluation
def minimax(chess_board, depth, short_castle, long_castle, white_k_moved, black_k_moved, White_turn, o_level, alpha, beta):
  
  o_short_castle = short_castle
  o_long_castle = long_castle
  o_white_k_moved = white_k_moved
  o_black_k_moved = black_k_moved
  o_White_turn = White_turn
  board = chess_board.copy()
  nodes = calculate_legal_moves(chess_board, White_turn, white_k_moved, black_k_moved)
  
  options = []
  
  if depth == 0:
    
    
    return evaluate_position(chess_board, White_turn, white_k_moved, black_k_moved, short_castle, long_castle)
  else:
    provisional_best = 0
    is_first = True
    
    for move in nodes:
      temp_sh_castle = short_castle.copy()
      temp_l_castle = long_castle.copy()
      temp_board = board.copy()
      if temp_board[move[0]] == 6:
        temp_sh_castle[1] = False
        temp_l_castle[1] = False
      if temp_board[move[0]] == -6:
        temp_sh_castle[0] = False
        temp_l_castle[0] = False
      if 56 in move:
        temp_l_castle[1] = False
      if 63 in move:
        temp_sh_castle[1] = False
      if 0 in move:
        temp_l_castle[0] = False
      if 7 in move:
        temp_sh_castle[0] = False
      temp_board[move[1]] = temp_board[move[0]]
      temp_board[move[0]] = 0
      

      score = (minimax(temp_board, depth - 1, temp_sh_castle, temp_l_castle, white_k_moved, black_k_moved, not White_turn, o_level, alpha, beta), move)
      
      if is_first:
        is_first = False
        if depth == o_level:
          best = score
        else:
          best = score[0]
      else:
       
        if White_turn == True:
          if depth == o_level:
            if best[0] < score[0]:
              best = score
          else:
            if best < score[0]:
              best = score[0]
        else:
          if depth == o_level:
            if best[0] > score[0]:
              best = score
          else:
            if best > score[0]:
              best = score[0]
      if depth == o_level:
        if White_turn and best[0] > alpha: #antes cambie White turn, así que doble reversa
          alpha = best[0]
        if not White_turn and best[0] < beta:
          beta = best[0]
      else:
        if White_turn and best > alpha: #vease 5 líneas antes
          alpha = best
        if not White_turn and best < beta:
          beta = best
      if alpha >= beta:
        
      
        white_k_moved = o_white_k_moved
        black_k_moved = o_black_k_moved
        White_turn = o_White_turn
        return best
      
      white_k_moved = o_white_k_moved
      black_k_moved = o_black_k_moved
      White_turn = o_White_turn
  if len(nodes) == 0: #si no quedan legales
    if White_turn:
      king_pos_minmax = 0
      i = 0
      for x in board:
        if x == 6:
          king_pos_minmax = i
          break
        else:
          i += 1
      if check_checks(White_turn, board, king_pos_minmax) == True:
        if depth == o_level:
          return (-float("inf"), ())
        else:
          return -float("inf")
      else:
        if depth == o_level:
          return (0, ())
        else:
          return 0
    else:
      king_pos_minmax = 0
      i = 0
      for x in board:
        if x == -6:
          king_pos_minmax = i
          break
        else:
          i += 1
      if check_checks(White_turn, board, king_pos_minmax) == True:
        if depth == o_level:
          return (float("inf"), ())
        else:
          return float("inf")
      else:
        if depth == o_level:
          return (0, ())
        else:
          return 0

      

  return best



White_turn = True
while True:
  if White_turn == True:
    x = calculate_legal_moves(chess_board, White_turn, white_k_moved, black_k_moved)
    if len(x) == 0:
      if check_checks(White_turn, board, king_position) == False:
        print("Stalemate")
      else:
        print("I won")
    while True:
      p = input("select coordinates ")
      try:
       
       start_square = 63 - get_index(p[0:2])
 
       
       piece_moved = chess_board[start_square]
    
       target_square = 63 - get_index(p[2:4])
      except:
        print("Invalid move")

      else:
        break

    
  else: 
    if len(x) == 0:
      if check_checks(White_turn, board, king_position) == False:
        print("Stalemate")
      else:
        print("You won")
    best_option = minimax(chess_board, 4, short_castle, long_castle, white_k_moved, black_k_moved, False, 4, -float("inf"), float("inf"))
    
    p = best_option[1]
    print(p)
  if p == "X":
    tries = int(input("how many times: "))
    total_white_time = 0
    total_black_time = 0
    for i in range(tries):
      start = time.perf_counter()
      calculate_legal_moves(chess_board, False, white_k_moved, black_k_moved)
      total_black_time += time.perf_counter() - start
      start = {time}.perf_counter()
      calculate_legal_moves(chess_board, True, white_k_moved, black_k_moved)
      total_white_time += time.perf_counter() - start
    print((total_white_time / tries, total_black_time / tries))
  elif p == "C":
    tries = int(input("how many times: "))
    total_white_time = 0
    total_black_time = 0
    for i in range(tries):
      king_position = 0
      index = 0
      for g in chess_board:
        if g == -6:
          king_position = i
        index += 1
      start = time.perf_counter()
      check_checks(False, chess_board, king_position)
      total_black_time += time.perf_counter() - start
      king_position = 0
      index = 0
      for g in chess_board:
        if g == 6:
          index += 1
      start = time.perf_counter()
      check_checks(True, chess_board, king_position)
      total_white_time += time.perf_counter() - start
    
    
    print(total_white_time / tries, total_black_time / tries)
    break
  elif p == "O-O":
    if White_turn == True and short_castle[1] == True:
      chess_board[60] = 0
      chess_board[63] = 0
      chess_board[61] = 4
      chess_board[62] = 6
    else:
      print(f"Nope: {move}")
  
      print(len(legal_moves))
  elif short_castle[0] == True and White_turn == False and p == (4, 6):
      chess_board[4] = 0
      chess_board[7] = 0
      chess_board[5] = 4
      chess_board[6] = 6
    
  elif p == "O-O-O":
    if White_turn == True and long_castle[1] == True:
      chess_board[60] = 0
      chess_board[56] = 0
      chess_board[59] = 4
      chess_board[58] = 6
    else:
      print(f"Nope: {move}")
  
      print(len(legal_moves))
  elif long_castle[0] == True and White_turn == False and p == (4, 2):
      chess_board[4] = 0
      chess_board[0] = 0
      chess_board[3] = 4
      chess_board[2] = 6
      
  else:
   if White_turn == True:      
     print(64 - get_index(p[0:2]))
     start_square = 64 - get_index(p[0:2])
 
     print(start_square)
     piece_moved = chess_board[start_square]
    
     target_square = 64 - get_index(p[2:4])  

  
     move = [start_square, target_square]
  
     legal_moves = calculate_legal_moves(chess_board, White_turn, white_k_moved, black_k_moved)
     if (start_square, target_square) in legal_moves:
       if White_turn == True and piece_moved == 1 and target_square <= 7:#start pawn promotion
         chess_board[target_square] = 5
       else:
         chess_board[target_square] = piece_moved
       chess_board[start_square] = 0
       display_chessboard()
       White_turn = not White_turn
     else:
       print(f"Nope: {move}")
   else: 
     piece_moved = chess_board[p[0]]
     target_square = p[1]
     if piece_moved == -1 and target_square >= 56:
       chess_board[target_square] = -5 #end pawn promotion
     else:
      
       chess_board[p[1]] = chess_board[p[0]]
     chess_board[p[0]] = 0
     display_chessboard()
     White_turn = not White_turn
    
         

   print(evaluate_position(chess_board, White_turn, white_k_moved, black_k_moved, long_castle.copy(), short_castle.copy()))
 

  
  



