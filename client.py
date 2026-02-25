import socket
import threading

server_ip = "192.168.1.8"   # change this for LAN
port = 5555

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((server_ip, port))

def receive():
    while True:
        try:
            message = client.recv(1024).decode()
            print(message)
        except:
            break

name = input("Enter your name: ")

def send():
    while True:
        message = input("")
        full_message = f"{name}: {message}"
        client.send(full_message.encode())

threading.Thread(target=receive).start()
threading.Thread(target=send).start()
