from datetime import datetime


class Watchdog:

    def __init__(self):
        self.last_tick = None
        self.tick_count = 0
        self.reconnect_count = 0

    # ---------------------------------
    # Called whenever a tick is received
    # ---------------------------------

    def heartbeat(self):
        self.last_tick = datetime.now()
        self.tick_count += 1

    # ---------------------------------
    # Called whenever scanner reconnects
    # ---------------------------------

    def reconnect(self):
        self.reconnect_count += 1

    # ---------------------------------
    # Seconds since last received tick
    # ---------------------------------

    def seconds_since_last_tick(self):

        if self.last_tick is None:
            return None

        return (datetime.now() - self.last_tick).total_seconds()

    # ---------------------------------
    # Connection considered stale?
    # ---------------------------------

    def is_stale(self, timeout=120):

        elapsed = self.seconds_since_last_tick()

        if elapsed is None:
            return False

        return elapsed > timeout

    # ---------------------------------
    # Status for logging
    # ---------------------------------

    def status(self):

        elapsed = self.seconds_since_last_tick()

        return {
            "tick_count": self.tick_count,
            "last_tick_seconds": elapsed,
            "reconnect_count": self.reconnect_count,
        }
