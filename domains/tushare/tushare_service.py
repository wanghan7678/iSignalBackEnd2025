import datetime
from abc import ABC, abstractmethod
from domains.entities.stock_signal import StockDayLine

class StockDataTushare(ABC):

    @abstractmethod
    async def get_day_lines_by_day(self, trade_date: datetime.date) -> list:
        pass
