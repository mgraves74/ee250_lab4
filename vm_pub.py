"""EE 250L Lab 04 Starter Code
Run vm_sub.py in a separate terminal on your VM."""

import paho.mqtt.client as mqtt
import time
from datetime import datetime
import socket

"""This function (or "callback") will be executed when this client receives 
a connection acknowledgement packet response from the server. """
def on_connect(client, userdata, flags, rc):
    print("Connected to server (i.e., broker) with result code "+str(rc))


if __name__ == '__main__':
    #get IP address
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM) # create UDP socket
    s.connect(('10.255.255.255', 1)) # attempt connection to unreachable ip address
    ip_address = s.getsockname()[0] # now get real ip address

    """your code here"""
    #create a client object
    client = mqtt.Client()
    
    #attach the on_connect() callback function defined above to the mqtt client
    client.on_connect = on_connect
    """Connect using the following hostname, port, and keepalive interval (in 
    seconds). We added "host=", "port=", and "keepalive=" for illustrative 
    purposes. You can omit this in python.
        
    The keepalive interval indicates when to send keepalive packets to the 
    server in the event no messages have been published from or sent to this 
    client. If the connection request is successful, the callback attached to
    `client.on_connect` will be called."""

    client.connect(host="broker.hivemq.com", port=1883, keepalive=60)

    """ask paho-mqtt to spawn a separate thread to handle
    incoming and outgoing mqtt messages."""
    client.loop_start()
    time.sleep(1)

    while True:
        #replace user with your USC username in all subscriptions
        client.publish("gravesma/ipinfo", f"{ip_address}")
        print(f"Publishing ip address: {ip_address}")
        time.sleep(4)

        #get date and time 
        """your code here"""
        now = datetime.now()
        current_date = now.strftime("%Y-%m-%d")  # Format: 2025-09-29
        current_time = now.strftime("%H:%M:%S")  # Format: 14:30:45
        
        #publish date and time in their own topics
        """your code here"""
        client.publish("gravesma/date", current_date)
        print(f"Publishing date: {current_date}")
        time.sleep(1)

        # Publish time to its own subtopic
        client.publish("gravesma/time", current_time)
        print(f"Publshing time: {current_time}")

        time.sleep(7) # delay before next send