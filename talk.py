import socket
#Prints heading
print("=" * 30)
print("TALKER".center(30))
print("=" * 30)
print()

Receiver = input("Recipient's IP: ")
while True:
    message = input("You:")
    Speaker = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    Speaker.connect((Receiver, 5000))
    Speaker.sendall(message.encode()) 
    Speaker.close()
