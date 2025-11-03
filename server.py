import socket
import threading
import json

HOST = '127.0.0.1'  # Standard loopback interface address (localhost)
PORT = 65432        # Port to listen on (non-privileged ports are > 1023)

clients = {}
lock = threading.Lock()

def handle_client(conn, addr):
    print(f"Connected by {addr}")
    user_id = None
    try:
        user_id = conn.recv(1024).decode()
        with lock:
            clients[user_id] = conn
        print(f"User {user_id} registered from {addr}")

        while True:
            data = conn.recv(1024)
            if not data:
                break

            message = json.loads(data.decode())
            recipient_id = message.get('recipient')
            msg_content = message.get('message')

            if recipient_id and msg_content:
                with lock:
                    recipient_conn = clients.get(recipient_id)
                
                if recipient_conn:
                    try:
                        response = {"sender": user_id, "message": msg_content}
                        recipient_conn.sendall(json.dumps(response).encode())
                    except socket.error:
                        # Handle error if recipient has disconnected
                        print(f"Failed to send message to {recipient_id}")
                else:
                    print(f"User {recipient_id} not found.")
                    conn.sendall(json.dumps({"error": f"User {recipient_id} not found."}).encode())

    except (json.JSONDecodeError, ConnectionResetError, socket.error) as e:
        print(f"An error occurred with {addr}: {e}")
    finally:
        if user_id:
            with lock:
                if user_id in clients:
                    del clients[user_id]
            print(f"User {user_id} from {addr} has disconnected.")
        conn.close()

def start_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        print(f"Server listening on {HOST}:{PORT}")
        while True:
            conn, addr = s.accept()
            threading.Thread(target=handle_client, args=(conn, addr)).start()

if __name__ == "__main__":
    start_server()
