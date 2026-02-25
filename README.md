Python LAN Chat Application

A simple multi-client chat application built using Python sockets.
It allows communication between devices connected to the same Wi-Fi network.

🚀 Features

TCP-based communication

Multi-client support

Works over LAN (same Wi-Fi)

Command Line Interface (CLI)

Supports mobile + laptop connection

🛠 Technologies Used

Python 3

Socket Programming

Multithreading

📌 How It Works

The laptop runs server.py

Other devices run client.py

All devices must be connected to the same Wi-Fi network

Clients connect using the server's local IP address

▶️ How To Run
1️⃣ Start the server
python3 server.py
2️⃣ Start the client
python3 client.py

Make sure to update the server IP in client.py before running.

📚 What I Learned

TCP socket programming

Client-server architecture

Handling multiple clients using threads

Basic networking concepts

Using Git and GitHub

🔮 Future Improvements

Add private messaging

Add message timestamps

Add encryption

Convert to GUI version
