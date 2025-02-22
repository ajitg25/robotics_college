#!/usr/bin/env python

import socket

server = socket.socket()
server.bind(('localhost', 9999))
server.listen(1)
print("Waiting for connection....")

while True:
    cs, addr = server.accept()

    print("Connected: {}".format(addr))

    #print("Recieved: {}".format(cs.recv(1024).decode()))

    cs.send('Hello world!')
    print("Recieved: {}".format(cs.recv(1024).decode()))

    cs.close()
    break
