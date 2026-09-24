# Algorithm

1. Create board of 9 blank cells, indexed 0–8:
       0 1 2
       3 4 5
       6 7 8
2. Set turn = 'X'
3. Define 8 winning lines: 3 rows, 3 columns, 2 diagonals

4. Repeat up to 9 times (max cells to fill):
     a. Display board
     b. If turn == X (Human):
          - Input pos
          - While board[pos] is not empty: re-prompt for pos
          - Place X at pos
        Else (Computer):
          - Try every empty cell: if placing O there wins → play it
          - Else try every empty cell: if X would win there next → play O there (block)
          - Else play a random empty cell
     c. Check all 8 lines: if any line has 3 identical symbols == turn
          → display board, declare turn as winner, STOP
     d. Switch turn (X <-> O)

5. If loop completes all 9 iterations with no winner → Draw

# Pseudocode
BEGIN
  board ← 9 empty cells (indices 0–8)
  lines ← all 8 winning triplets (rows, columns, diagonals)
  turn ← 'X'

  REPEAT up to 9 times:
      DISPLAY board

      IF turn = 'X' THEN                     // Human
          READ pos
          WHILE board[pos] is not empty:
              READ pos again
          board[pos] ← 'X'
      ELSE                                    // Computer
          IF some empty cell makes 'O' win THEN
              PLACE 'O' there
          ELSE IF some empty cell would let 'X' win next THEN
              PLACE 'O' there (block)
          ELSE
              PLACE 'O' in a random empty cell
          END IF
      END IF

      IF any line has 3 same symbols = turn THEN
          DISPLAY board
          PRINT turn, "wins!"
          BREAK
      END IF

      turn ← ('O' if turn = 'X' else 'X')
  END REPEAT

  IF loop finished all 9 rounds without a winner THEN
      PRINT "Draw!"
  END IF
END
