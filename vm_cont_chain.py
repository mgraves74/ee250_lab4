import paho.mqtt.client as mqtt
import time

# func subsribe to recieve from ping
def on_connect(client, userdata, flags, rc):
    print("Connected with rc " + str(rc))
    # subscribe to ping
    client.subscribe("gravesma/ping")
    client.message_callback_add("gravesma/ping", on_message_ping)

# func on msg to receive and add 1 ping --> pong
def on_message_ping(client, userdata, msg):
    num = int(msg.payload.decode())
    print(f"Received from ping: {num}")
    time.sleep(1) # quick delay
    new_num = num + 1
    client.publish("gravesma/pong", str(new_num))
    print(f"Published to pong: {new_num}")

if __name__ == '__main__':
    client = mqtt.Client()
    client.on_connect = on_connect
    
    rpi_ip = "172.20.10.11"

    # connect to rpi
    client.connect(host=f"{rpi_ip}", port=1883, keepalive=60)
    client.loop_forever()