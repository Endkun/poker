from websockets.sync.server import serve
import poker

my_clients = []
bets = {}
chips = {}


def handler(ws):
    if len(my_clients) >= 3:
        ws.send("満員です")
        return

    my_clients.append(ws)
    chips[ws] = 5000

    try:
        ws.send("チップ数:5000")
        if len(my_clients) == 3:
            for c in my_clients:
                c.send("3人がそろったのでゲームを開始します！")
        else:
            ws.send("相手を待っています")

        while True:
            x = ws.recv()

            if len(my_clients) < 3:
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

            if 1 <= bet <= 1000 and bet <= chips[ws]:
                bets[ws] = bet
                chips[ws] -= bet
                ws.send(f"チップ数:{chips[ws]}")
                ws.send("掛け金を受け取りました。相手を待っています。")

            if len(bets) == 3:
                player1, player2, player3, dealer = poker.deal()

                hands = {
                    my_clients[0]: player1,
                    my_clients[1]: player2,
                    my_clients[2]: player3
                }

                for c in my_clients:
                    other1 = my_clients[1 - my_clients.index(c)]
                    other2 = my_clients[2 - my_clients.index(c)]

                    c.send(
                        f"掛け金が決まりました！ "
                        f"あなた:{bets[c]} / 相手1:{bets[other1]} / 相手2:{bets[other2]}\n"
                        f"ゲーム開始！\n"
                        f"あなたの手札:{hands[c]}"
                    )
            else:
                ws.send("掛け金は1~1000の間です")   
    finally:
        if ws in my_clients:
            my_clients.remove(ws)
            chips.pop(ws, None)
            bets.clear()
            for c in my_clients:
                c.send("相手が退出しました")


my_server = serve(handler, "localhost", 8765)
my_server.serve_forever()
