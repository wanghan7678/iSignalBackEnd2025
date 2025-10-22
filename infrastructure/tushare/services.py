import datetime
import tushare as ts
from domains.tushare.tushare_service import StockDataTushare
from domains.entities.stock_signal import StockDayLine



class TushareReader(StockDataTushare):
    async def get_day_lines_by_day(self, trade_date: datetime.date) -> list:
        pro = ts.pro_api()
        result = []
        df = await pro.daily(trade_date='20180810')
        dl = df.to_dict(orient='records')
        for row in dl:
            result.append(StockDayLine.model_validate(row))
        return result

