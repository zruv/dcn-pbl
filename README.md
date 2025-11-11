# Simple Terminal-Based Private Messaging Application

This project is a simple terminal-based private messaging application that allows multiple clients to connect to a central server and exchange private messages in a one-to-one fashion. The application is built using Python's `socket` library for network communication and `threading` for concurrent client handling.

## Tech Stack

| Component            | Technology |
| -------------------- | ---------- |
| **Programming Language** | Python     |
| **Core Library**     | `socket`   |
| **Concurrency**      | `threading`|
| **Data Serialization** | `json`     |

## Features

-   **Centralized Server**: Manages client connections and routes messages.
-   **Multiple Clients**: Supports multiple clients connecting concurrently.
-   **Unique Client IDs**: Each client is identified by a unique ID upon connection.
-   **Private Messaging**: Clients can send messages to a specific recipient using their unique ID.
-   **Concurrent Communication**: The server uses threading to handle multiple clients simultaneously. The client uses threading to send and receive messages at the same time.
-   **Graceful Disconnection**: The server handles client disconnections and removes them from the list of active clients.

## How to Run

### 1. Start the Server

Open a terminal and run the `server.py` script. The server will start listening for incoming connections.

```bash
python server.py
```

The server will print a message indicating that it is listening on `127.0.0.1:65432`.

### 2. Start a Client

Open a new terminal for each client you want to connect. Run the `client.py` script.

```bash
python client.py
```

-   The client will prompt you to enter a **unique ID**. This ID will be used to identify you in the chat.
-   After connecting, you can send a message by entering the **recipient's ID** and the **message content**.

### Example

**Terminal 1: Server**
```
$ python server.py
Server listening on 127.0.0.1:65432
```

**Terminal 2: Client "Alice"**
```
$ python client.py
Enter your unique ID: alice
Connected to server on 127.0.0.1:65432 as alice
Enter recipient ID: 
```

**Terminal 3: Client "Bob"**
```
$ python client.py
Enter your unique ID: bob
Connected to server on 127.0.0.1:65432 as bob
Enter recipient ID: alice
Enter message: Hello Alice!
```

**Terminal 2: Client "Alice" (Receives the message)**
```
$ python client.py
Enter your unique ID: alice
Connected to server on 127.0.0.1:65432 as alice
Enter recipient ID: 
From bob: Hello Alice!
```
