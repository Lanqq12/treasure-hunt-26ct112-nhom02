ban_do = [
    "..X..X..",
    "X...X..X",
    "..XX..X.",
    ".X...X..",
    "...X...X",
    "X...XX.O",
]


def xet_o(hang, cot):
    o = ban_do[hang][cot]
    if o == "X":
        return "thua"
    if o == "O":
        return "thang"
    return "dang choi"
