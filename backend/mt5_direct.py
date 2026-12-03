import MetaTrader5 as mt5

# 1. Connect to the open MT5 terminal
if not mt5.initialize():
    print("initialize() failed, error code =", mt5.last_error())
    quit()

print("Connected to MT5!")
print(f"Account: {mt5.account_info().login}")

# 2. Get the current price of EURUSDm (based on your screenshot)
symbol = "EURUSDm" 
tick = mt5.symbol_info_tick(symbol)

if tick:
    print(f"Current Price for {symbol}: Bid={tick.bid}, Ask={tick.ask}")
else:
    print(f"Failed to get price for {symbol}. Error: {mt5.last_error()}")

# 3. Disconnect
mt5.shutdown()
print("Disconnected.")