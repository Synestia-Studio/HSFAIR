# - Import Required Libraries
from datetime import datetime, timezone
from collections import defaultdict
import matplotlib.pyplot as plt
import requests
import json
import time
import os
import re

# - Base API URL
HYPIXEL_BASE_URL = "https://api.hypixel.net/v2"
# - Hypixel API Key
HYPIXEL_API_KEY = os.environ.get("MINECRAFT_HYPIXEL_API", "NO API KEY")
# - Minecraft Personal UUID
MINECRAFT_PERSONAL_UUID = os.environ.get("MINECRAFT_UUID", "NO UUID")


def ts_to_dt(ts):
    return datetime.fromtimestamp(ts / 1000, tz=timezone.utc)