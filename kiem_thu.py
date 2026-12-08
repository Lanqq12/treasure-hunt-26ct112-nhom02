import io, contextlib
from unittest.mock import patch
import game as g

route = ['Right', 'Down', 'Down', 'Left', 'Down', 'Down', 'Right', 'Right', 'Up', 'Right', 'Right', 'Down', 'Right', 'Right', 'Down', 'Right']
ar={'Up':'↑','Down':'↓','Left':'←','Right':'→'}
win=''.join(ar[k] for k in route)
cases=[('Mở rồi thoát','Q',(0,0,0,'dang choi')),('Biên trên','↑',(0,0,0,'dang choi')),('Biên trái','←',(0,0,0,'dang choi')),('Phím lạ','Z',(0,0,0,'dang choi')),('Sang phải','→',(0,1,1,'dang choi')),('Xuống ô trống','→↓',(1,1,2,'dang choi')),('Lên ô trống','→↓↑',(0,1,3,'dang choi')),('Sang trái','→←',(0,0,2,'dang choi')),('Chạm mìn','→→',(0,2,2,'thua')),('Khóa sau thua','→→←',(0,2,2,'thua')),('Chơi lại sau thua','→→R',(0,0,0,'dang choi')),('Biên dưới','→↓↓←↓↓→→↓↓',(5,2,9,'dang choi')),('Đến kho tàng',win,(5,7,16,'thang')),('Khóa sau thắng',win+'←',(5,7,16,'thang')),('Chơi lại sau thắng',win+'R',(0,0,0,'dang choi'))]
original=g.ve_ban_do
for title,keys,expected in cases:
    seq=''.join({'↑':'\xe0H','↓':'\xe0P','←':'\xe0K','→':'\xe0M'}.get(k,k) for k in keys)
    seq=iter(seq if keys.endswith('Q') else seq+'Q');seen=[]
    def render(*args):
        buf=io.StringIO()
        with contextlib.redirect_stdout(buf):original(*args)
        seen.append((args,buf.getvalue()))
    with patch.object(g.os,'system',return_value=0),patch.object(g.msvcrt,'getwch',side_effect=lambda:next(seq)),patch.object(g,'ve_ban_do',side_effect=render):g.choi()
    assert seen[-1][0]==expected,(title,seen[-1])
    print("ĐẠT |", title, "|", keys, "|", seen[-1][0])

print("Tổng cộng: 15/15 đạt.")
