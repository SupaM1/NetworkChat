#Import dependencies
import socket
import time

#Create socket
discoverer = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)


discoverer.bind (("0.0.0.0",  5001))
discoverer.settimeout(1)
end = time.time()+3
found = []
while time.time() < end:
    
    try:
        data, address = discoverer.recvfrom(1024)
        if address[0] not in found:
            found.append(address[0])
            print(data.decode(), address[0])
    except socket.timeout:
        pass
