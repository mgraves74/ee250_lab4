import paho.mqtt.client as mqtt
import time

# func subsribe to recieve from pong
def on_connect(client, userdata, flags, rc):
    print("Connected with rc " + str(rc))
    # subscribe to pong
    client.subscribe("gravesma/pong")
    client.message_callback_add("gravesma/pong", on_message_pong)

# func on msg to get num and add 1 pong --> ping
def on_message_pong(client, userdata, msg):
    num = int(msg.payload.decode())
    print(f"Received from pong: {num}")
    time.sleep(1) # quick delay
    new_num = num + 1
    client.publish("gravesma/ping", str(new_num))
    print(f"Published to ping: {new_num}")

if __name__ == '__main__':
    client = mqtt.Client()
    client.on_connect = on_connect
    
    rpi_ip = "172.20.10.11"

    # connect to rpi
    client.connect(host=f"{rpi_ip}", port=1883, keepalive=60)
    
    client.loop_start()
    time.sleep(1)
    
    # start chain
    client.publish("gravesma/ping", "0")
    print("Published to ping: 0")
    
    client.loop_forever()