import socket
import threading

nickname = input("hãy hập nickname của bạn: ")

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(('127.0.0.1',9090))

def receive():
    while True:
        try:
            message = client.recv(1024).decode('utf-8')

            if message == 'NICK':
                client.send(nickname.encode('utf-8'))
            else:
                print(message)
        except:
            print('đã có lỗi xảy ra!!')
            client.close()
            break
def write():
    while True:
        message = f'{nickname}: {input('')}'

        client.send(message.encode('utf-8'))

receive_thread = threading.Thread(target=receive)
receive_thread.start()

write()