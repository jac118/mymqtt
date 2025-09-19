import paho.mqtt.client as mqtt
import ssl
import threading

# === CONFIGURATION ===
BROKER = "f48aae9cc5ed4a89b083372d351cc40f.s1.eu.hivemq.cloud"
PORT = 8883
USERNAME = "hivemq.webclient.1758278579702"
PASSWORD = "6L,7xuMb3$AXUyIjp%9<"
CHAT_TOPIC = "chat/room1"  # Shared chat room topic

# === ASK USER FOR NAME ===
name = input("👤 Enter your name: ")

# === CALLBACKS ===
def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("✅ Connected to HiveMQ Cloud!")
        client.subscribe(CHAT_TOPIC)
        print(f"📡 Subscribed to: {CHAT_TOPIC}")
    else:
        print("❌ Failed to connect, return code:", rc)

def on_message(client, userdata, msg):
    message = msg.payload.decode()
    if not message.startswith(f"{name}:"):  # Don't show your own messages
        print(f"\n📩 {message}")
        print("💬 Your message: ", end='', flush=True)

# === MQTT SETUP ===
client = mqtt.Client()
client.username_pw_set(USERNAME, PASSWORD)
client.tls_set(tls_version=ssl.PROTOCOL_TLS)
client.on_connect = on_connect
client.on_message = on_message
client.connect(BROKER, PORT, keepalive=60)

# Start MQTT loop in a background thread
threading.Thread(target=client.loop_forever, daemon=True).start()

# === USER INPUT LOOP ===
while True:
    msg = input("💬 Your message: ")
    if msg.strip():
        full_msg = f"{name}: {msg}"
        client.publish(CHAT_TOPIC, full_msg)
