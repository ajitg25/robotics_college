#!/usr/bin/env python3
import struct
import socket
import time

HOST = "127.0.0.1"  # The server's hostname or IP address
PORT = 65432  # The port used by the server

def send_msg(sock, msg):
    # Prefix each message with a 4-byte length (network byte order)
    msg = struct.pack('>I', len(msg)) + msg
    # msg = bytes(msg, 'utf-8')
    sock.sendall(msg)

def recv_msg(sock):
    # Read message length and unpack it into an integer
    raw_msglen = recvall(sock, 4)
    if not raw_msglen:
        return None
    msglen = struct.unpack('>I', raw_msglen)[0]
    # Read the message data
    return recvall(sock, msglen)

def recvall(sock, n):
    # Helper function to recv n bytes or return None if EOF is hit
    data = bytearray()
    while len(data) < n:
        packet = sock.recv(n - len(data))
        if not packet:
            return None
        data.extend(packet)
    return data

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
    sock.connect((HOST, PORT))
    # sock.sendall(b"Hello, world")
    # data = sock.recv(1024)
    # print(f"Received {data!r}")
    while True:
        time.sleep(1)
        print("d")
        x = str(input())
        msg = bytes(x, 'utf-8')

        send_msg(sock,msg)
        data = recv_msg(sock)
        print(f"Received {data!r}")

