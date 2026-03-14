import socket

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM, 262)
s.bind(('0.0.0.0', 5201))
s.listen(1)

print("MPTCP Server Started， wating for h1 connect...")
conn, addr = s.accept()
print(f"Connected！ \nSource IP: {addr}")


while True:
    if not conn.recv(1024 * 1024):
        break

s.close()
print('Server closed.')