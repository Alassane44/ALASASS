P=../v/bin/python
($P c45/debut.py; $P c45/part2.py; $P c45/part3.py) > c45/a.log 2>&1 &
($P c45/part4.py 2342 3200 c45_p4a.mp4; $P c45/part4.py 3200 4059 c45_p4b.mp4) > c45/b.log 2>&1 &
wait; echo fini > c45/fin
