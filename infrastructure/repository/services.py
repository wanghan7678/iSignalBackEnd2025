import datetime

from domains.repository.stock_data_service import StockDataRepository
from domains.entities.stock_signal import StockDayLine, SignalData
from models import StockDayLineOrm

class StockDataRecorder(StockDataRepository):

    async def get_signal_data(self, trade_date: datetime.date, length: int) -> SignalData:
        pass

    async def get_day_line(self, ts_code: str, trade_date: datetime.date) -> StockDayLine:
        pass

    async def get_day_lines_by_day(self, trade_date: datetime.date) -> list:
        pass

    async def add_day_lines(self, day_lines: list):
        for line in day_lines:
            stock_line = StockDayLineOrm(**line.dict())
            await stock_line.save()
