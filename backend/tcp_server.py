import socket

# Create a TCP/IP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(('127.0.0.1', 5555))
server_socket.listen(1)

print("Executo Server: Waiting for MT5 to connect on port 5555...")

# Wait for a connection
conn, addr = server_socket.accept()
print("MT5 Connected!")

try:
    while True:
        # Receive data from MT5
        data = conn.recv(1024).decode('utf-8')
        if not data:
            break
        print(f"Received from MT5: {data}")
        
        # Send confirmation back to MT5
        conn.sendall(b"EXECUTED_OK")
finally:
    conn.close()