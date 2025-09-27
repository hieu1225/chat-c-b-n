import socket
import threading 

HOST = '127.0.0.1'
PORT = 9090

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

clients = []
nicknames= []

def broadcast(massage):
    for client in clients:
        client.send(massage)
    
def handle(client):
    while True:
        try:
            massage = client.recv(1024)
            broadcast(massage)
        except:
            index = clients.index(client)
            clients.remove(client)
            client.close()

            nickname = nicknames[index]
            nicknames.remove(nickname)

            broadcast(f'{nickname} đã rời khỏi phòng!'.encode('utf-8'))
            break

def receive():
    print(f'đang lắng nghe từ {HOST}:{PORT}')
    while True:
       
        client, address = server.accept()
        print(f'có kết nối từ {str(address)}')

        client.send('NICK'.encode('utf-8'))
        nickname = client.recv(1024).decode('utf-8')

        nicknames.append(nickname)
        clients.append(client)

        print(f'nickname của client mới tham gia là {nickname}')
        broadcast(f'{nickname} đã tham ga phòng chat!'.encode('utf-8'))
        client.send('bạn đã kết nói tới server thanh công!'.encode('utf-8'))

        thread = threading.Thread(target=handle, args=(client,))
        thread.start()

receive()