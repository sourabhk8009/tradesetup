from data.groww_client import GrowwClient

client = GrowwClient()

data = client.get_reliance_candles()

print(data)
