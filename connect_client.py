import paho.mqtt.client as mqtt
import ssl

# HiveMQ Cloud details
BROKER = "59e654a4519648bb938c2f1ee820d1b7.s1.eu.hivemq.cloud "
PORT = 8883
USERNAME = "hivemq.webclient.1758283394202"
PASSWORD = "JABvX>m$1w9a,K:4p6Hf"
TOPIC = "#"


# Callback when connected
def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("✅ Connected to HiveMQ Cloud!")
        client.subscribe(TOPIC)
    else:
        print("❌ Failed to connect, return code:", rc)


# Callback when a message is received
def on_message(client, userdata, msg):
    print(f"📩 {msg.topic}: {msg.payload.decode()}")


# Setup client
client = mqtt.Client()
client.username_pw_set(USERNAME, PASSWORD)

# Enable TLS/SSL
client.tls_set(tls_version=ssl.PROTOCOL_TLS)

# Assign callbacks
client.on_connect = on_connect
client.on_message = on_message

# Connect and loop
client.connect(BROKER, PORT, keepalive=60)
client.loop_forever()

