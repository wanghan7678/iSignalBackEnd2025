import datetime
from dataclasses import dataclass
from pydantic import BaseModel

class StockSignal(BaseModel):
    instrument: str
    signal_type: str
    predict_values: list
    predict_dates: list


class StockDayLine(BaseModel):
    ts_code: str
    high: float
    low: float
    open: float
    close: float
    pre_close: float
    change: float
    change_pct: float
    vol: float
    amount: float
    trade_date: datetime.date


@dataclass(frozen=True)
class SignalData:
    data: list
    dates: list
    start_date: datetime.date
    end_date: datetime.date

