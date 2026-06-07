# load sudoku data in a list of lists
# one solver is going via checking which numbers exist in row,column,square and checks for all others, if its only one place it, else do nothing. move on to next empty field.
import time
import random

VALID_SET = {1, 2, 3, 4, 5, 6, 7, 8, 9}


def check_size(sudoku):
    # return True for okay size 9x9, return False if its not the case.
    if len(sudoku) == 9:
        for row in sudoku:
            if len(row) != 9:
                return False
    else:
        return False
    return True


def check_sudoku(sudoku):
    # return True if no mistakes, return False as soon as one mistake is found
    if not check_size(sudoku):
        return False

    for i in range(9):
        row = set(sudoku[i])
        col = set([sudoku[r][i] for r in range(9)])

        if row != VALID_SET or col != VALID_SET:
            return False

    for r1 in range(0, 9, 3):
        for c1 in range(0, 9, 3):
            box = []
            for r2 in range(3):
                for c2 in range(3):
                    box.append(sudoku[r1 + r2][c1 + c2])
            if set(box) != VALID_SET:
                return False

    return True


def get_compars(sudoku, row, col):
    # given a list of lists and a coordinate either return one single digit or a list of possible digits.
    if sudoku[row][col] is not None:
        return -1

    # get values from same row
    items = sudoku[row][:]
    # get values from same col
    for r in range(9):
        items.append(sudoku[r][col])
    # 4x8 -> box 1x2 -> via // 3
    base_r, base_c = (row // 3) * 3, (col // 3) * 3
    for r in range(3):
        for c in range(3):
            items.append(sudoku[base_r + r][base_c + c])

    items_set = set(items)
    items_set.discard(None)

    candidates = VALID_SET - items_set

    return candidates


def check_cell(sudoku, row, col, cell=None):
    cell = sudoku[row][col] if cell is None else cell
    if cell is None:
        return -1

    for c in range(9):
        if cell == sudoku[row][c]:
            if c != col:
                return False

    for r in range(9):
        if cell == sudoku[r][col]:
            if r != row:
                return False

    base_r, base_c = (row // 3) * 3, (col // 3) * 3
    for r in range(3):
        for c in range(3):
            if cell == sudoku[base_r + r][base_c + c]:
                if (base_r + r) != row and (base_c + c) != col:
                    return False

    return True


def map_unknown(sudoku):
    unknown = []
    for r in range(9):
        for c in range(9):
            if sudoku[r][c] is None:
                unknown.append((r, c))
    return unknown


def print_sudoku(sudoku):
    if not check_size(sudoku):
        print("NO SUDOKU HERE")
        return None

    for row in range(9):
        for col in range(9):
            digit = sudoku[row][col] if sudoku[row][col] is not None else " "

            if col == 8:
                print(digit)
            elif col == 2 or col == 5:
                print(digit, end=" | ")
            else:
                print(digit, end=" ")
        if row == 2 or row == 5:
            print("---------------------")


def gen_sudoku(entries, seed=42):
    sudoku = [[None for _ in range(9)] for _ in range(9)]

    def fill_sudoku(sudoku):
        for row in range(9):
            for col in range(9):
                if sudoku[row][col] is None:
                    numbers = list(range(1, 10))
                    random.shuffle(numbers)

                    for n in numbers:
                        sudoku[row][col] = n
                        if check_cell(sudoku, row, col):
                            if fill_sudoku(sudoku):
                                return True

                    sudoku[row][col] = None

                    return False
        return True

    fill_sudoku(sudoku)

    removed = []
    i = 0
    while i < entries:
        r, c = random.randint(0, 8), random.randint(0, 8)

        if (r, c) not in removed:
            sudoku[r][c] = None
            removed.append((r, c))
            i += 1

    return sudoku


def solve_sudoku(sudoku, verbose=False):
    sudoku = [s[:] for s in sudoku]
    unknown_list = map_unknown(sudoku)
    if verbose:
        print(f"{len(unknown_list)} unknown digits")

    progress = True
    while len(unknown_list) > 0 and progress:
        unknown_update = []
        progress = False

        for r, c in unknown_list:
            candidates = get_compars(sudoku, r, c)
            if candidates == -1:
                print("Error the field already contains a digit")
            elif len(candidates) == 1:
                sudoku[r][c] = candidates.pop()
                progress = True
            elif len(candidates) > 1:
                unknown_update.append((r, c))
            else:
                print(f"Undefined behaviour: {candidates}")

        unknown_list = unknown_update

    return sudoku


def main():
    sudoku = gen_sudoku(10, random.random())
    sudoku_solved = solve_sudoku(sudoku, verbose=False)

    start_time = time.perf_counter()
    if check_sudoku(sudoku_solved):
        end_time = time.perf_counter()
        print(f"Solver finished in {end_time - start_time:.6f} seconds!")


if __name__ == "__main__":
    main()
