import socket
import threading
import sys

host = "0.0.0.0"
port = 5555

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind((host, port))
server.listen()

clients = []

def broadcast(message, sender):
    for client in clients:
        if client != sender:
            client.send(message)

def handle(client):
    while True:
        try:
            message = client.recv(1024)
            broadcast(message, client)
        except:
            clients.remove(client)
            client.close()
            break

print("Server running on port 5555...")

try:
    while True:
        client, addr = server.accept()
        print("Connected:", addr)
        clients.append(client)
        thread = threading.Thread(target=handle, args=(client,))
        thread.start()

except KeyboardInterrupt:
    print("\nShutting down server...")

    for client in clients:
        client.close()

    server.close()
    sys.exit(0)
