#!/usr/bin/env python
import socket

c = socket.socket()
c.connect(("localhost",9999))
print("Enter your name:")
name = input()
c.send(bytes(name,'utf-8'))
print("connected")
print(c.recv(1024).decode())

