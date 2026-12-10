
import json
import paho.mqtt.subscribe as subscribe

class MQTT:

    #TODO : Make the username and password part of the .env
    def __init__(self,port=1883,username="",password="",topic=""):
        self.username='robot'
        self.password='robot'
        self.broker="192.168.0.188"
        self.port=port
        self.topic=topic

    def connect_mqtt():
        return 


    def listen_to_mqtt(self,topic):
        #TODO : Implement the listener

        msg = subscribe.simple(
            topic,
            hostname=self.broker,
            port=1883,
            auth={
                "username": self.username,
                "password": self.password
            },
        )

        payload = json.loads(msg.payload.decode("utf-8"))

        print(payload)



        return {}