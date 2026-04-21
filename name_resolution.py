import socket

def get_ip_address(url):
    try:
        host_ip = socket.gethostbyname(url)
        print("Hostname :", url)
        print("IP Address :", host_ip)
    except socket.gaierror:
        print("Unable to get hostname and IP address")

if __name__ == "__main__":
    url = "www.ltce.in"
    get_ip_address(url)