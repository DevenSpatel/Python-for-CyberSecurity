import socket

#First socket program
'''s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)


try:
    s.connect(('google.com', 80))
    print("Connection Established")   
except socket.error as e:
    print("Connection failed", e)
finally:
    s.close()'''


#Second program, retrived local socket address aswell as endpoint address
'''s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.connect(('google.com', 80))

print("Local Address: ", s.getsockname())
print("Remote Address: ", s.getpeername())

s.close()'''


