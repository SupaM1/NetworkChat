import socket
Receiver = input("Recipient's IP: ")
while True:
    Speaker = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    Speaker.connect((Receiver, 5000))
    message = input("You:" \
"")
    Speaker.sendall(message.encode()) 
    Speaker.close()
