from datetime import datetime, timezone

def ts_to_dt(ts):
    return datetime.fromtimestamp(ts / 1000, tz=timezone.utc)