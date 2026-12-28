#import dependencies
import socket
import time

#Open Socket
announcer = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
announcer.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)


#Send
while True:
    announcer.sendto(socket.gethostname().encode(),("255.255.255.255", 5001))
    time.sleep(1)