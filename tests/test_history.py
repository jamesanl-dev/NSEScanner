from app.services.history_service import HistoryService

history = HistoryService()

df = history.warmup("RELIANCE.NS")

print(df.tail())
