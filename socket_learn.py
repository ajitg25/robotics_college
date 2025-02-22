import socket

ip = socket.gethostbyname("www.google.com")#googles ip address
iv = socket.gethostbyname(socket.gethostname())
#192.168.43.154 ip address of device

print(ip)
print(iv)

server = socket.socket(socket.AF_INET,socket.SOCK_STREAM)

print(f"{server} \nDONE")
port = 80
server.connect((ip,port))
print("the socket has successfully connected to google")
print()

#######################################
s = socket.socket()
port = 12345
s.bind(("192.168.43.154", port))
print(f"socket bind to port : {port}")

s.listen(5)
print("listening")

while True:
    c, addr = s.accept()
    print(f"c:{c}  addr:{addr}")
    print(f"got connection from {addr}")

    c.send("Thank you for connecting ".encode())
    c.close()
    break