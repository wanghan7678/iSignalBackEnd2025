from tortoise import fields, models

class StockBasicInfo(models.Model):
    ts_code = fields.CharField(max_length=40, primary_key=True)
    name = fields.CharField(max_length=200, null=False)
    exchange = fields.CharField(max_length=40)
    is_hs = fields.BooleanField(default=False)
    status = fields.CharField(max_length=5, default="L")
    market = fields.CharField(max_length=50)
    company_info = fields.OneToOneField(model_name="models.StockCompanyInfo",
                                        on_delete=fields.CASCADE,
                                        related_name="stock_basic")


class StockCompanyInfo(models.Model):
    id = fields.CharField(max_length=11, primary_key=True)
    ts_code = fields.CharField(max_length=40)
    name = fields.CharField(max_length=200, null=False)
    company_id = fields.CharField(max_length=200)
    chairman = fields.CharField(max_length=40)
    manager = fields.CharField(max_length=40)
    security = fields.CharField(max_length=40)
    reg_capital = fields.FloatField()
    setup_date = fields.DateField(null=True)
    country = fields.CharField(max_length=20, default="China")
    province = fields.CharField(max_length=20)
    city = fields.CharField(max_length=20)
    website = fields.CharField(max_length=100)
    email = fields.CharField(max_length=100)
    office = fields.CharField(max_length=100)
    business = fields.TextField()
    business_scope = fields.TextField()
    introduction = fields.TextField()
    update_at = fields.DateField()


class StockDayLineOrm(models.Model):
    id = fields.CharField(max_length=100)
    ts_code = fields.CharField(max_length=100)
    trade_date = fields.DateField()
    open = fields.FloatField()
    high = fields.FloatField()
    low = fields.FloatField()
    close = fields.FloatField()
    change = fields.FloatField()
    pct_change = fields.FloatField()
    vol = fields.FloatField()
    amount = fields.FloatField()
    stock = fields.ForeignKeyField(model_name="models.StockBasicInfo", related_name="day_line")

    class Meta:
        table = "stock_day_line"


class StockSignal(models.Model):
    ts_code = fields.CharField(max_length=40)
    signal_date = fields.DateField()
    predict_date = fields.DateField()
    signal_name = fields.CharField(max_length=100)
    signal_type = fields.CharField(max_length=100)
    predict_value = fields.FloatField()
    validate_value = fields.FloatField()
    signal_data_type = fields.CharField(max_length=40)
    predict_data_type = fields.CharField(max_length=40)
    signal_data = fields.TextField()
    predict_data = fields.TextField()
    stock = fields.ForeignKeyField(model_name="models.StockBasicInfo", related_name="stock_signal")



