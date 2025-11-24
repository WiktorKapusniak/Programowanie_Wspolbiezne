import os
import sysv_ipc


# for i in range(0, 3):
#     mq.send(s.encode(),True,1)
#     print('1 wysyĹa')
    
    
wejsciowa = sysv_ipc.MessageQueue(10)
wyjsciowa = sysv_ipc.MessageQueue(11)
for i in range(10):
    wejsciowa.send('Niemcy'.encode(),True,os.getpid())
    while True:
        s, t = wyjsciowa.receive(True,os.getpid())
        s = s.decode()
        print("Client1: odebralem %s  " % s)
        break