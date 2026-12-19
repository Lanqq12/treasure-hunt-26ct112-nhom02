import msvcrt

from ban_do import ban_do, xet_o
from di_chuyen import di_chuyen
from giao_dien import in_ban_do


def doc_phim():
    phim = msvcrt.getwch()
    if phim in ("\xe0", "\x00"):
        huong = {"H": "len", "P": "xuong", "K": "trai", "M": "phai"}
        return huong.get(msvcrt.getwch(), "")
    return phim.lower()


def ve_ban_do(hang, cot, so_buoc, trang_thai):
    in_ban_do(ban_do, hang, cot, so_buoc, trang_thai)


def choi():
    while True:
        hang, cot, so_buoc = 0, 0, 0
        trang_thai = "dang choi"

        while True:
            ve_ban_do(hang, cot, so_buoc, trang_thai)
            phim = doc_phim()
            if phim == "q":
                return
            if phim == "r":
                break
            if trang_thai != "dang choi":
                continue

            hang_moi, cot_moi = di_chuyen(ban_do, hang, cot, phim)
            if (hang_moi, cot_moi) == (hang, cot):
                continue

            hang, cot = hang_moi, cot_moi
            so_buoc += 1
            trang_thai = xet_o(hang, cot)


if __name__ == "__main__":
    choi()
