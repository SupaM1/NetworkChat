#Import dependencies
import socket
import time

#Create socket
discoverer = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)


discoverer.bind (("0.0.0.0",  5001))

while True:
    data, address = discoverer.recvfrom(1024)
    print(data.decode(), address[0])