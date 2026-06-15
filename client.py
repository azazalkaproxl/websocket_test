import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('172.22.240.1', 8765))

client.send('Heyyo'.encode())
print(client.recv(1024))
