import socket
import pandas as pd
#custom libs:
import dataBase
import members

df = pd.read_csv("ids.csv", index_col="ID")

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as serverSocket:
    serverSocket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    serverSocket.bind(("127.0.0.1", 5554))
    serverSocket.listen()
    print("Server is listening in port 5554")
    conn, addr = serverSocket.accept()
    
    while True:
        data = conn.recv(1024).decode('utf-8')
        if not data:
            print("Client disconnected")
            exit()
        userID, passwd = data.split(",")
        userID = userID.strip().upper()

        if userID in df.index:
            selectedID = userID
        
            if df.loc[selectedID, "password"] == passwd:
                status = "Passed"
            else:
                status = "Incorrect Password"
        else:
            status = "User ID not found"
        conn.sendall(status.encode('utf-8'))

        if status == "Passed":
            break
# user registering and giving prevelegies:
    user = members.makeMember(userID, df.loc[userID, "name"])
    if user is None:
        conn.sendall("Unknown member".encode('utf-8'))
    else:
        user.run(conn)
