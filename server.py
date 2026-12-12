from websockets.sync.server import serve

my_clients = []
bets = {}


def handler(ws):
    if len(my_clients) >= 2:
        ws.send("満員です")
        return

    my_clients.append(ws)

    try:
        if len(my_clients) == 2:
            for c in my_clients:
                c.send("2人がそろったのでゲームを開始します！")
        else:
            ws.send("相手を待っています")

        while True:
            x = ws.recv()

            if len(my_clients) < 2:
                ws.send("まだ相手がそろっていません")
                continue

            if ws in bets:
                ws.send("すでに掛け金を決定しています")
                continue

            try:
                bet = int(x)
            except ValueError:
                ws.send("数字を入力してください")#掛け金は1~1000

                continue

            if 1 <= bet <= 1000:
                bets[ws] = bet
                ws.send("掛け金を受け取りました")

                if len(bets) == 2:
                    for c in my_clients:
                        other = my_clients[1 - my_clients.index(c)]
                        c.send(f"掛け金が決まりました！ あなた:{bets[c]} / 相手:{bets[other]}")
            else:
                ws.send("掛け金は1~1000の間です")   
    finally:
        if ws in my_clients:
            my_clients.remove(ws)
            bets.clear()
            for c in my_clients:
                c.send("相手が退出しました")


my_server = serve(handler, "localhost", 8765)
my_server.serve_forever()
