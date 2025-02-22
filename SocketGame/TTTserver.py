#!/usr/bin/env python3
import struct
import socket
import time

HOST = "127.0.0.1"  # The server's hostname or IP address
PORT = 65432  # The port used by the server

def send_msg(sock, msg):
    # Prefix each message with a 4-byte length (network byte order)
    msg = struct.pack('>I', len(msg)) + msg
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


with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen()
    conn, addr = s.accept()
    with conn:
        # while True:
        #     print_board()
        #     get_move()
        #     s.send()
        #     s.recv()
        #     update_state()

        # while True:
        #     s.recv()
        #     update_state()
        #     print_board()
        #     get_move()
        #     s.send()




        print(f"Connected by {addr}")
        while True:
            data = recv_msg(conn)
            if not data:
                break
            # conn.sendall(data+b"Ajit")
            send_msg(conn,data+b"Ajit")


