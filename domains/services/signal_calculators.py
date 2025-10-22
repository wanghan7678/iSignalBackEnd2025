import datetime

from domains.entities.stock_signal import SignalData, StockSignal
from domains.repository.stock_data_service import StockDataRepository
from infrastructure.util import is_sorted, is_descending
import domains.config as cf

class SignalCalculators:

    def __init__(self, repository: StockDataRepository):
        self.repository = repository
        self.signal_data = None

    async def cal_tech_signals(self, trade_date: datetime.date) -> list:
        self.signal_data = await self.repository.get_signal_data(trade_date, 60)
        last_five = self.signal_data.data[-5:]
        result = []
        if is_sorted(last_five):
            signal = StockSignal()
            signal.signal_date = self.signal_data.end_date
            signal.data_type = cf.SIGNAL_TYPE_CONTUP
            result.append(signal)
        return result
        