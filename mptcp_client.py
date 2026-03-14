import socket
import time

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM, 262)
s.connect(('10.0.0.4', 5201))

data = b'x' * 65536    # testing data (64KB)
print("Starting MPTCP Bandwidth test (for 10 sec)...")

start_time = time.time()
sent_bytes = 0

# Sending data for 10 sec
while time.time() - start_time < 10:
    s.sendall(data)
    sent_bytes += len(data)

duration = time.time() - start_time
mbps = (sent_bytes * 8) / (duration * 1_000_000)

print(f"\nFinished！")
print(f"Total bandwidth: {mbps:.2f} Mbps")
s.close()