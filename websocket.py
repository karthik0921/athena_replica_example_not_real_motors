import requests
from websockets.sync.client import connect


def request(url,data=None,type="POST"):
    if type=="POST":
        response=requests.post(url,data=data)
    else:
        raise NotImplementedError()

    if 200<= response.status_code <300:
        body=response.json()
        return body
    else:
        raise NotImplementedError()

class WebsocketConnect:

    def __init__(self):
        self.websocket=None

    def connect(self):
        self.websocket=connect("ws://localhost:8000/ws")
        print("Connected")

    def send_websocket_command(self,command):
        self.websocket.send(command)
        msg=self.websocket.recv()
        print(msg)
        return msg

    def disconnect(self):
        self.websocket.close()
        print("Disconnected")

if __name__ == "__main__":

    websocket=WebsocketConnect()
    websocket.connect()

    websocket.send_websocket_command("initialize all_motors")
    websocket.send_websocket_command("run x")
    websocket.send_websocket_command("run y")
    websocket.send_websocket_command("run z")
    websocket.send_websocket_command("run theta")
    websocket.send_websocket_command("exit")

    websocket.disconnect()