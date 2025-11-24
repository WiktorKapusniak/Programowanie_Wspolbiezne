import signal
from time import sleep
import time
import sysv_ipc
import os
baza ={
    "Polska":"Warszawa",
    "Niemcy":"Berlin",
    "Francja":"Paryz",
    "Wlochy":"Rzym",
    "Hiszpania":"Madryt"
}
wejsciowa = sysv_ipc.MessageQueue(10, sysv_ipc.IPC_CREAT)
wyjsciowa = sysv_ipc.MessageQueue(11, sysv_ipc.IPC_CREAT)

def exit_handler(signum, frame):
    print("Otrzymano SIGINT — zamykam serwer.")
    wyjsciowa.remove()
    wejsciowa.remove()
    exit(0)
signal.signal(signal.SIGINT, exit_handler)

while True:
    s, t = wejsciowa.receive(True,0)
    s = s.decode()
    print("Serwer: odebralem %s  " % s)
    if s in baza:
        odp = baza[s]
    else:
        odp = "Nie ma takiego kraju w bazie"
    time.sleep(2)
    wyjsciowa.send(odp.encode(), True, t)
