import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

# PARAMS
ticker = 'BNB-USD'
start_date = '2025-01-01'
end_date = '2025-10-24'
timeframe = '1h'
initial_capital = 10000.0

# GETTING DATA 
print(f"Fetching {timeframe} data for {ticker} from {start_date} to {end_date}...")

data = yf.download(ticker, start=start_date, end=end_date, interval=timeframe)

if data.empty:
    print("No data fetched")
else:
    print("Data fetched successfully!")

    capital = initial_capital
    trades = []

    print("running simulation...")

    # loop through each candle stick (row in dataframe)
    # stop at '-1' because we need the next candle to close the position
    for i in range(len(data)-1):
        current_candle = data.iloc[i]
        next_candle = data.iloc[i+1]

        entry_price = current_candle['Close'].item()
        exit_price = next_candle['Close'].item()
        trade_pnl = 0

        # determine the trade based on the current candle's direction
        # LONG POSITION
        if current_candle['Close'].item() > current_candle['Open'].item():
            position_type = 'LONG'
            units_bought = capital / entry_price
            trade_pnl = (exit_price - entry_price) * units_bought

        # SHORT POSITION
        elif current_candle['Close'].item() < current_candle['Open'].item():
            position_type = 'SHORT'
            units_sold = capital / entry_price
            trade_pnl = (entry_price - exit_price) *units_sold

        if trade_pnl != 0:
            capital += trade_pnl
            trades.append({
                'entry_time': current_candle.name,
                'position_type': position_type,
                'entry_price': entry_price,
                'exit_price': exit_price,
                'pnl': trade_pnl,
                'capital': capital
            })

    print('Simulation complete!')

    # RESULT
    if not trades:
        print('No trades were made during the simulation')

    else:
        trades_df = pd.DataFrame(trades)

        final_capital = trades_df['capital'].iloc[-1]
        total_pnl = final_capital - initial_capital
        pnl_percentage = (total_pnl / initial_capital) * 100

        print("\n--- SIMULATION RESULT ---")
        print(f"Initial Capital: ${initial_capital:,.2f}")
        print(f"Final Capital: ${final_capital:,.2f}")
        print(f"Total PnL: ${total_pnl:,.2f}")
        print(f"PnL Percentage: ${pnl_percentage:,.2f}%")
        print(f"Total Trades: ${len(trades_df)}")
        
        plt.figure(figsize=(12, 6))
        plt.plot(trades_df['entry_time'], trades_df['capital'], label='Portfolio Value')
        plt.title(f'Portfolio Growth for {ticker} ({timeframe})')
        plt.xlabel('Date')
        plt.ylabel('Portfolio Value ($)')
        plt.legend()
        plt.grid(True)
        plt.show()