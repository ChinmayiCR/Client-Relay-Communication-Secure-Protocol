import socket
import threading

# Server settings
HOST = '127.0.0.1'  # Localhost
PORT = 8080         # Any free port

# To store connected clients
clients = {}

def handle_client(conn, addr, client_id):
    print(f"[+] Client {client_id} connected from {addr}")
    try:
        while True:
            msg = conn.recv(1024).decode()
            if not msg:
                break
            print(f"Message from {client_id}: {msg}")

            # Determine the target client
            target_id = 'client2' if client_id == 'client1' else 'client1'
            if target_id in clients:
                clients[target_id].sendall(f"{client_id}: {msg}".encode())
            else:
                conn.sendall("Target client not connected.".encode())
    except Exception as e:
        print(f"[!] Error with {client_id}: {e}")
    finally:
        conn.close()
        del clients[client_id]
        print(f"[-] {client_id} disconnected")

def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen(2)
    print(f"[+] Relay Server listening on {HOST}:{PORT}")

    while True:
        conn, addr = server.accept()

        # Assign client ID based on connection order
        client_id = 'client1' if 'client1' not in clients else 'client2'
        clients[client_id] = conn

        thread = threading.Thread(target=handle_client, args=(conn, addr, client_id))
        thread.start()

if __name__ == "__main__":
    main()