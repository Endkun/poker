<!DOCTYPE html>
<html lang="ja">
<body>

    <input id="message">
    <button onclick="send()">送信</button>
    <div id="result"></div>

    <script>
        const ws = new WebSocket("ws://localhost:8765");

        function send() {
            const x = document.getElementById("message").value;
            ws.send(x);
        }

        ws.onmessage = function(e) {
            document.getElementById("result").textContent = e.data;
        };
    </script>

</body>
</html>