#Import libraries
import socket
import sys
import threading

#Define listen
def listen():

    #Prints heading
    print("=" * 30)
    print("LISTENER".center(30))
    print("=" * 30)
    print()

    listener = socket.socket(socket.AF_INET, socket.SOCK_STREAM) #Define the socket as listener
    listener.bind (("0.0.0.0",  5000)) #Reserve the port on my computer
    listener.listen() #listen for new messages


    print("New Messages:") #Write a heading to show where the new messages will appear
    while True:
        connection, address = listener.accept() #Establish the connection and get the details of it
        message = connection.recv(1024) #Listen for messages on the connection that was just established using the details just gathered

    #Fetch Device Name
        try:
            DeviceName = socket.gethostbyaddr(address[0])[0]
        except OSError:
            DeviceName = address[0]

        print(f'{DeviceName}:{message.decode()}') #print the IP address and then a colon followed by the message (that has just been decoded)
        connection.close()

#Define talk
def talk():
    #Prints heading
    print("=" * 30)
    print("TALKER".center(30))
    print("=" * 30)
    print()

    Receiver = sys.argv[1]
    while True:
        message = input("You:")
        Speaker = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        Speaker.connect((Receiver, 5000))
        Speaker.sendall(message.encode()) 
        Speaker.close()

#Start Listener
threading.Thread(target=listen, daemon=True).start() #Start listening function
talk()