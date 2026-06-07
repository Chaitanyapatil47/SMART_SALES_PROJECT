# inventory/ml_models.py
import pandas as pd
from statsmodels.tsa.arima.model import ARIMA
from .models import Sale
import warnings
warnings.filterwarnings("ignore") # Ignore statistical warnings for cleaner terminal output

def forecast_sales(product_id, steps=7):
    # Fetch historical sales for the specific product
    sales = Sale.objects.filter(product_id=product_id).order_by('date')
    
    if sales.count() < 10:
        return "Error: Need at least 10 historical sales records to generate a forecast."

    # Convert database records to a Pandas DataFrame
    data = list(sales.values('date', 'quantity_sold'))
    df = pd.DataFrame(data)
    df['date'] = pd.to_datetime(df['date'])
    df.set_index('date', inplace=True)

    try:
        # Train the ARIMA model
        model = ARIMA(df['quantity_sold'], order=(5, 1, 0))
        model_fit = model.fit()
        
        # Forecast the next 'n' steps
        forecast = model_fit.forecast(steps=steps)
        # Return as a list of rounded integers
        return [int(round(x)) for x in forecast.tolist()]
    except Exception as e:
        return str(e)