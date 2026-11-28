def test_websocket_echo(client):
    with client.websocket_connect("/ws") as websocket:
        websocket.send_text("Hello server")
        response = websocket.receive_text()
        assert response == "Server received: Hello server"