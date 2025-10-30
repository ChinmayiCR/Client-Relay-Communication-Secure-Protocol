import socket
import threading

HOST = '127.0.0.1'
PORT = 8080

def receive_messages(sock):
    while True:
        try:
            msg = sock.recv(1024).decode()
            if not msg:
                break
            print(f"\n{msg}")
        except:
            break

def main():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((HOST, PORT))
    print("[+] Connected to Relay Server.")
    print("Type messages to send to the other client. Type 'exit' to quit.\n")

    threading.Thread(target=receive_messages, args=(client,), daemon=True).start()

    while True:
        msg = input("")
        if msg.lower() == 'exit':
            break
        client.sendall(msg.encode())

    client.close()
    print("[!] Disconnected.")

if __name__ == "__main__":
    main()