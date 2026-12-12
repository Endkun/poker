from websockets.sync.server import serve

my_clients = []

def handler(ws):
    my_clients.append(ws)

    try:
        while True:
            x = ws.recv()

            for c in my_clients:
                c.send(x)

    finally:
        my_clients.remove(ws)

my_server = serve(handler, "localhost", 8765)
my_server.serve_forever()