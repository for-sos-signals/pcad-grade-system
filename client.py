import socket
import os

def clear():
    os.system("cls" if os.name == "nt" else "clear")

host = "127.0.0.1"
port = 5554

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as clientSocket:
    clientSocket.connect((host, port))

    leftover = ""   # anything that arrived together with "Passed"

    # --- login ---
    while True:
        while True:
            memberID = input("Enter your ID: ")
            if memberID == "" or "," in memberID:
                print("ID must consist of ONLY 0-9 and letters.")
            else:
                break

        while True:
            password = input("Enter your password: ")
            if "," in password:
                print("Password must consist of ONLY 0-9 and letters.")
            else:
                break

        clientSocket.sendall(f"{memberID},{password}".encode('utf-8'))
        msg = clientSocket.recv(1024).decode('utf-8')

        if msg.startswith("Passed"):
            leftover = msg[len("Passed"):].lstrip("\n")
            break
        print(msg)          # wrong ID/password message

    clear()

    # --- menu loop ---
    while True:
        if leftover:                 # use the menu that came with "Passed"
            received, leftover = leftover, ""
        else:
            received = clientSocket.recv(4096).decode('utf-8')

        if not received or received == "Bye.":
            print(received)
            break
        answer = input(received + " ")
        clientSocket.sendall(answer.encode('utf-8'))
        clear()
