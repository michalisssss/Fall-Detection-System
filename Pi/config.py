import os

# MQTT broker configuration
MQTT_BROKER = "localhost"
MQTT_PORT = 1883
MQTT_TOPIC = "home/fall-detection/#"
MQTT_USER = "fall_hub"
MQTT_PASS = "MQTT_PASSWORD"

# Must match ROOM_NAME in ESP32's config.h (case-sensitive)
EXPECTED_ROOMS = ["bathroom", "kitchen", "living_room", "bedroom"]

# 2 minutes without heartbeat = node down
HEARTBEAT_TIMEOUT_SEC = 120

# Contact names
PRIMARY_CONTACT_NAME = "child"
SECONDARY_CONTACT_NAME = "family"

# Telegram bot configuration
TELEGRAM_BOT_TOKEN = "8254400683:AAEvVhYp4R7X9Rytm1x53MuOZA7L16XJlGo"

# Primary contact receives the first alert
TELEGRAM_CHAT_PRIMARY = "8728165971"

# Secondary contact (group chat) receives escalation alert
TELEGRAM_CHAT_SECONDARY = "-5546381841"

# Escalation delay (15 seconds more than the ESP32 escalation timeout so there is no double escalation)
ESCALATION_DELAY_SEC = 195 # 3 minutes and 15 seconds

# Event log file - logs are stored with the scripts
LOG_FILE = os.path.join(os.path.dirname(__file__), "events.jsonl")