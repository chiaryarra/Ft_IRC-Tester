import socket

class IRCClient:

    def __init__(self, host, port):
        self.host = host
        self.port = port
        self.timeout = 3

    def connect(self):
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.sock.connect((self.host, self.port))
        self.sock.settimeout(self.timeout)

    def close(self):
        self.sock.close()
    
    def send(self, message):
        message += "\r\n"
        message = message.encode()
        self.sock.sendall(message)
    
    def receive(self):
        response = self.sock.recv(4096)
        response = response.decode()
        return response
    
    def read_all(self):
        pass
    
    def register(self, password, nickname, username, realname):
        self.send(f"PASS {password}")
        self.send(f"NICK {nickname}")
        self.send(f"USER {username} 0 * :{realname}")

    def join(self, channel):
        self.send(f"JOIN {channel}")

    def privmsg(self, target, message):
        self.send(f"PRIVMSG {target} :{message}")

    def part(self, channel, message=""):
        self.send(f"PART {channel} {message}")

    def quit(self, message=""):
        self.send(f"QUIT {message}")
    
    def nick(self, nickname):
        self.send(f"NICK {nickname}")
    
    def user(self, username, realname):
        self.send(f"USER {username} 0 * {realname}")
    
    def password(self, password):
        self.send(f"PASS {password}")        
    



