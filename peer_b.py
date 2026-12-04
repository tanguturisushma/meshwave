import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("127.0.0.1", 5000))
server.listen(5)

print("Server is waiting for connection...")

conn, addr = server.accept()
print("Connected by:", addr)

conn.close()
server.close()