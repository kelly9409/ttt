SIZE = 15        # 판 크기 (3×3)
WIN = 5         # 몇 개를 이으면 이기나
EMPTY = '·'     # 빈 칸 ·
 
 
# [블록 1] 빈 판 만들기 : SIZE×SIZE 2차원 리스트
def make_board():
    board = []
    for r in range(SIZE):
        row = []
        for c in range(SIZE):
            row.append(EMPTY)
        board.append(row)
    return board
 
 
# [블록 2] 둘 수 있는 칸인가? : 판 안이고, 비어 있어야 한다
def can_place(board, r, c):
    if not (0 <= r < SIZE and 0 <= c < SIZE):
        return False
    return board[r][c] == EMPTY

# [블록 3] (r, c)에서 (dr, dc) 방향으로 같은 돌이 몇 개 이어지나 (시작 칸 제외)
def count_dir(board, r, c, dr, dc):
    stone = board[r][c]
    count = 0
    r = r + dr
    c = c + dc
    while 0 <= r < SIZE and 0 <= c < SIZE and board[r][c] == stone:
        count += 1
        r = r + dr
        c = c + dc
    return count

# [블록 4] 방금 둔 (r, c)로 이겼는가? : 4방향(─ │ ╲ ╱) 검사
def is_win(board, r, c):
    for dr, dc in [(0, 1), (1, 0), (1, 1), (1, -1)]:
        total = 1 + count_dir(board, r, c, dr, dc) + count_dir(board, r, c, -dr, -dc)
        if total >= WIN:
            return True
    return False

# [블록 5] 판이 꽉 찼는가? (무승부 확인)
def is_full(board):
    for row in board:
        if EMPTY in row:
            return False
    return True
 
 
# [블록 6] 다음 차례 : X ↔ O
def next_turn(stone):
    if stone == 'X':
        return 'O'
    return 'X'
  
# [블록 7] 판을 화면용 글자로 (콘솔용)
def board_text(board):
    lines = ['   0 1 2']
    for r in range(SIZE):
        lines.append(str(r) + '  ' + ' '.join(board[r]))
    return '\n'.join(lines)
