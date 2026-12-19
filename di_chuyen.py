def di_chuyen(ban_do, hang, cot, phim):
    if phim == "len" and hang > 0:
        hang -= 1
    elif phim == "xuong" and hang < len(ban_do) - 1:
        hang += 1
    elif phim == "trai" and cot > 0:
        cot -= 1
    elif phim == "phai" and cot < len(ban_do[hang]) - 1:
        cot += 1
    return hang, cot
