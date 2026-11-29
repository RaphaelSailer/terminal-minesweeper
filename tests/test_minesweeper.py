from minesweeper import (
    Game,
    Move,
    Cell,
    MINE_COUNT,
    ROWS,
    COLS,
    neighbors,
    all_cells,
    is_on_board,
    count_adjacent_mines,
    new_game,
    place_mines,
    toggle_flag,
    apply_move,
    reveal,
    flood_fill,
    is_won,
    is_lost,
)


def test_corner_has_correct_neighbors():
    assert len(neighbors((0, 0))) == 3
    assert len(neighbors((0, 5))) == 5
    assert len(neighbors((3, 7))) == 8
    assert (5, 7) not in neighbors((5, 7))


def test_correct_cells_are_on_board():
    assert is_on_board((0, 0))
    assert is_on_board((8, 8))
    assert is_on_board((-1, 0)) is False
    assert is_on_board((0, -1)) is False
    assert is_on_board((9, 0)) is False
    assert is_on_board((0, 9)) is False


def test_adjacent_mine_count():
    mines = frozenset([(1, 1), (1, 2), (2, 2), (3, 2), (3, 6)])
    assert count_adjacent_mines((2, 1), mines) == 4
    assert count_adjacent_mines((2, 3), mines) == 3
    assert count_adjacent_mines((1, 3), mines) == 2
    assert count_adjacent_mines((2, 7), mines) == 1
    assert count_adjacent_mines((8, 1), mines) == 0


def test_new_game():
    game = new_game()
    assert len(game.mines) == 0
    assert game.revealed == frozenset()
    assert game.flagged == frozenset()


def test_place_mines():
    mines = place_mines((4, 4))
    safe_cells = frozenset(neighbors((4, 4))) | frozenset({(4, 4)})
    assert len(mines) == MINE_COUNT
    assert all(mine not in safe_cells for mine in mines)


def test_first_reveal():
    mines_placed_game = reveal(new_game(), (6, 5))
    assert len(mines_placed_game.mines) == MINE_COUNT
    assert mines_placed_game.exploded is None
    assert (6, 5) in mines_placed_game.revealed


def test_toggle_flag():
    game = Game(mines=frozenset({(0, 0)}))
    flagged_game = toggle_flag(game, (3, 4))
    assert (3, 4) in flagged_game.flagged
    assert flagged_game._replace(flagged=game.flagged) == game


def test_apply_move_flag():
    game = Game(mines=frozenset({(0, 0)}))
    move = Move(action='flag', cell=(1, 1))
    flagged_game = apply_move(game, move)
    assert (1, 1) in flagged_game.flagged
    assert flagged_game._replace(flagged=game.flagged) == game

def test_apply_move_reveal():
    game = Game(mines=frozenset({(0, 0)}))
    move = Move(action='reveal', cell=(1, 1))
    revealed_game = apply_move(game, move)
    assert revealed_game.revealed == frozenset({(1, 1)})
    assert revealed_game._replace(revealed=game.revealed) == game


def test_is_lost():
    lost_game = Game(mines=frozenset({(0, 0)}), exploded=(0, 0))
    not_lost_game = Game(mines=frozenset({(0, 0)}))
    assert is_lost(lost_game) == True
    assert is_lost(not_lost_game) == False

def test_is_won():
    cells = all_cells()
    mines = frozenset(cells[:MINE_COUNT])
    safe = frozenset(cells) - mines
    won_game = Game(mines=mines, revealed=safe)
    lost_game = won_game._replace(exploded=(0, 0))
    unfinished_game = won_game._replace(revealed=safe-frozenset({(8, 8)}))
    assert is_won(won_game) == True
    assert is_won(lost_game) == False
    assert is_won(unfinished_game) == False


def test_flood_fill_no_spread():
    mines = frozenset({(0, 0)})
    opened = flood_fill((1, 1), mines, frozenset())
    assert opened == frozenset({(1, 1)})


def test_flood_fill_mine_wall():
    mines = frozenset((row, 4) for row in range(ROWS))
    expected = frozenset([(row, col) for row in range(ROWS) for col in range(4)])
    opened = flood_fill((1, 1), mines, frozenset())
    assert opened == expected


def test_flood_fill_flagged_cell():
    mines = frozenset((row, 4) for row in range(ROWS))
    flagged = frozenset({(3, 3)})
    expected = frozenset([(row, col) for row in range(ROWS) for col in range(4)])
    expected = expected - flagged
    opened = flood_fill((1, 1), mines, flagged)
    assert opened == expected


def test_reveal_mine_exploded():
    game = Game(mines=frozenset({(0, 0)}))
    result = reveal(game, (0, 0))
    assert result == game._replace(exploded=(0, 0))


def test_reveal_safe_cell():
    game = Game(mines=frozenset({(0, 0)}))
    result = reveal(game, (1, 1))
    assert result.revealed == frozenset({(1, 1)})
    assert result._replace(revealed=game.revealed) == game


def test_reveal_keeps_old_reveals():
        game = Game(mines=frozenset({(0, 0)}), revealed=frozenset({(0, 1)}))
        after = reveal(game, (1, 1))
        assert after.revealed == frozenset({(1, 1), (0, 1)})