import datetime
from abc import ABC, abstractmethod
from domains.entities.stock_signal import SignalData
from domains.entities.stock_signal import StockDayLine

class StockDataRepository(ABC):

    @abstractmethod
    async def get_signal_data(self, trade_date: datetime.date, length: int) -> SignalData:
        pass

    @abstractmethod
    async def get_day_line(self, ts_code: str, trade_date: datetime.date) -> StockDayLine:
        pass

    @abstractmethod
    async def get_day_lines_by_day(self, trade_date: datetime.date) -> list:
        pass

    @abstractmethod
    async def add_day_lines(self, day_lines: list):
        pass