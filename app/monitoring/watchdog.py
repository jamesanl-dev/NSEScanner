from datetime import datetime

class Watchdog:
    def __init__(self):
        self.last_tick=None
        self.tick_count=0
        self.reconnect_count=0
    def heartbeat(self):
        self.last_tick=datetime.now()
        self.tick_count+=1
    def reconnect(self):
        self.reconnect_count+=1
    def is_stale(self,timeout):
        if self.last_tick is None:
            return False
        return (datetime.now()-self.last_tick).total_seconds()>timeout
    def status(self):
        age=None
        if self.last_tick:
            age=(datetime.now()-self.last_tick).total_seconds()
        return {"tick_count":self.tick_count,"reconnect_count":self.reconnect_count,"last_tick_seconds":age}
