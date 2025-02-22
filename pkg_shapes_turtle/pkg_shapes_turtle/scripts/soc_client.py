#!/usr/bin/env python

import socket

client = socket.socket()

#data = input("Enter data: ")
client.connect(('localhost', 9999))
#client.send(str(data))

print(client.recv(1024).decode())

data = input("Enter data: ")
client.send(str(data))
