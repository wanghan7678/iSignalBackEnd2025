import datetime

from domains.repository.stock_data_service import StockDataRepository
from domains.tushare.tushare_service import StockDataTushare

class RecordService:

    def __init__(self, repository:StockDataRepository, tushare: StockDataTushare):
        self.rp = repository
        self.ts = tushare

    async def read_and_save_day_line(self, trade_date: datetime.date):
        lines = await self.ts.get_day_lines_by_day(trade_date=trade_date)
        await self.rp.add_day_lines(day_lines=lines)