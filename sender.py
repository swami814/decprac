import socket

MCAST_GRP = '224.1.1.1'
MCAST_PORT = 5007

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
sock.setsockopt(socket.IPPROTO_IP, socket.IP_MULTICAST_TTL, 2)

print("Multicast Sender Started...")

while True:
    message = input("Enter message to send to group: ")
    if message.lower() == "bye":
        break
    sock.sendto(message.encode(), (MCAST_GRP, MCAST_PORT))
    print("Message sent to group")