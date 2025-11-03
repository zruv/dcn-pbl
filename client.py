import socket
import threading
import json

HOST = '127.0.0.1'  # The server's hostname or IP address
PORT = 65432        # The port used by the server

def receive_messages(sock):
    while True:
        try:
            data = sock.recv(1024)
            if not data:
                break
            message = json.loads(data.decode())
            if 'error' in message:
                print(f"Server error: {message['error']}")
            else:
                print(f"From {message['sender']}: {message['message']}")
        except (OSError, json.JSONDecodeError):  # Handle socket errors and JSON errors
            break

def write_messages(sock):
    while True:
        try:
            recipient = input("Enter recipient ID: ")
            if not recipient:
                break
            message_content = input("Enter message: ")
            if not message_content:
                break
            
            message = {
                'recipient': recipient,
                'message': message_content
            }
            sock.sendall(json.dumps(message).encode())
        except (OSError, KeyboardInterrupt):  # Handle socket errors and Ctrl+C
            break

def start_client():
    user_id = input("Enter your unique ID: ")
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((HOST, PORT))
        print(f"Connected to server on {HOST}:{PORT} as {user_id}")
        sock.sendall(user_id.encode())

        receive_thread = threading.Thread(target=receive_messages, args=(sock,))
        receive_thread.daemon = True
        receive_thread.start()

        write_thread = threading.Thread(target=write_messages, args=(sock,))
        write_thread.daemon = True
        write_thread.start()

        # Keep the main thread alive to allow daemon threads to run
        while receive_thread.is_alive() and write_thread.is_alive():
            pass

if __name__ == "__main__":
    start_client()
