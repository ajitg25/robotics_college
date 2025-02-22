#!/usr/bin/env python
import socket

s = socket.socket()
print("socket created")

s.bind(('localhost',9999))
s.listen(5)

print("waiting for connections")

while True:
	c , addr = s.accept()
	name = c.recv(1024).decode()
	
	print("connected with", addr , name)

	c.send(bytes("welcom to sockettt",'utf-8'))
	c.close()