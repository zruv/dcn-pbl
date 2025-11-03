# Simple Terminal-Based Private Messaging Application using Socket Programming

## Objective

This project aims to provide a practical understanding and hands-on experience in designing and implementing a simple terminal-based private messaging application using socket programming. Students will explore theoretical aspects, implement the concept of one-to-one communication, and learn how to manage unique client identifications.

## Tech Stack

| Component | Technology |
|---|---|
| **Programming Language** | Python |
| **Core Library** | `socket` |
| **Threading** | `threading` |
| **Data Serialization** | `json` |

## Project Steps

### Step 1: Understanding Socket Programming

-   **Goal:** Grasp the fundamental concepts of sockets and how they facilitate network communication.
-   **Tasks:**
    -   Research and understand the basics of TCP/IP and UDP protocols.
    -   Learn about the client-server architecture.
    -   Study the `socket` library in Python and its key functions: `socket()`, `bind()`, `listen()`, `accept()`, `connect()`, `send()`, `recv()`.

### Step 2: Designing the Private Messaging Application

-   **Goal:** Outline the architecture and functionality of the private messaging application.
-   **Tasks:**
    -   Decide on the core features: private one-to-one messaging between authenticated clients.
    -   Design the communication protocol to include sender and recipient identification for each message.
    -   Plan the structure of the server and client scripts, focusing on unique user ID registration upon connection.
    -   Implement `json` for serializing and deserializing messages to include metadata like sender and recipient.

### Step 3: Implementing the Server

-   **Goal:** Write the server-side script that will manage private message routing.
-   **Tasks:**
    -   Create a socket and bind it to a specific address and port.
    -   Listen for incoming connections from clients.
    -   Accept new connections and create a new thread for each client to handle communication concurrently.
    -   Implement a mechanism to register new clients with a unique, user-provided ID.
    -   Maintain a mapping of client IDs to their respective connection objects.
    -   Server receives JSON messages containing recipient ID and message content.
    -   Route messages from one client to a specific recipient client based on their ID.
    -   Handle client disconnections gracefully, removing their ID from the active client list.

### Step 4: Implementing the Client

-   **Goal:** Write the client-side script that will allow users to connect to the server and send/receive private messages.
-   **Tasks:**
    -   Create a socket and connect to the server's address and port.
    -   Prompt the user for a unique ID upon connection and send it to the server for registration.
    -   Create two threads: one for sending messages to the server and another for receiving messages from the server.
    -   Implement a command-line interface to allow users to input a recipient ID and a message.
    -   Formulate messages as JSON objects including the recipient's ID and the message content before sending.
    -   Display received messages clearly, indicating the sender.

### Step 5: Testing and Debugging

-   **Goal:** Ensure the private messaging application works as expected and fix any issues.
-   **Tasks:**
    -   Run the server and multiple clients to test the private messaging functionality.
    -   Test for edge cases, such as clients disconnecting abruptly or attempting to send messages to non-existent users.
    -   Use print statements or a debugger to identify and fix any bugs.