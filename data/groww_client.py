import os
from dotenv import load_dotenv
from growwapi import GrowwAPI

load_dotenv()

API_KEY = os.getenv("GROWW_API_KEY")
API_SECRET = os.getenv("GROWW_API_SECRET")


class GrowwClient:

    def __init__(self):
        access_token = GrowwAPI.get_access_token(
            api_key=API_KEY,
            secret=API_SECRET
        )

        self.groww = GrowwAPI(access_token)

    def get_reliance_candles(self):

        response = self.groww.get_historical_candles(
            trading_symbol="RELIANCE",
            exchange=self.groww.EXCHANGE_NSE,
            segment=self.groww.SEGMENT_CASH,
            start_time="2026-12-01 09:15:00",
            end_time="2026-12-01 15:30:00",
            interval_in_minutes=5
        )

        return response
