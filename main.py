from client.irc_client import IRCClient

client = IRCClient("127.0.0.1", 8080)

client.connect()

client.send("USER Chiara 0 * :Chiara Barreto")
client.send("NICK Kiki")
client.send("PASS 123")
print(client.receive())

client.close()
