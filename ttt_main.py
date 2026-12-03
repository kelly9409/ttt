from ttt_utils import *
 
board = make_board()
stone = 'X'
print('틱택토 — 가로 · 세로 · 대각선으로 3개를 먼저 이으면 승리!')
 
while True:
    print(board_text(board))
    try:
        text = input(f'{stone} 차례 (행 열) : ').split()
        r = int(text[0])
        c = int(text[1])
    except (ValueError, IndexError):
        print('숫자 두 개를 띄어 쓰세요. 예) 1 2')
        continue
    if not can_place(board, r, c):
        print('둘 수 없는 칸입니다.')
        continue
 
    board[r][c] = stone
    if is_win(board, r, c):
        print(board_text(board))
        print(f'{stone} 승리!')
        break
    if is_full(board):
        print(board_text(board))
        print('무승부!')
        break
    stone = next_turn(stone)