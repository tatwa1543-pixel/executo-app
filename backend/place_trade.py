import MetaTrader5 as mt5

# 1. Connect to MT5
if not mt5.initialize():
    print("initialize() failed")
    quit()

symbol = "EURUSDm"
lot = 0.01
sl_pips = 20
tp_pips = 40

# 2. Get current price and point value
tick = mt5.symbol_info_tick(symbol)
point = mt5.symbol_info(symbol).point
price = tick.ask # We are doing a BUY, so we use the Ask price

# 3. Calculate SL and TP prices (MT5 uses 5 digits, so 1 pip = 10 points)
sl_price = price - (sl_pips * 10 * point)
tp_price = price + (tp_pips * 10 * point)

# 4. Prepare the order request
request = {
    "action": mt5.TRADE_ACTION_DEAL,
    "symbol": symbol,
    "volume": lot,
    "type": mt5.ORDER_TYPE_BUY,
    "price": price,
    "sl": sl_price,
    "tp": tp_price,
    "deviation": 10,
    "magic": 12345,
    "comment": "Executo Test",
    "type_time": mt5.ORDER_TIME_GTC,
    "type_filling": mt5.ORDER_FILLING_IOC,
}

print(f"Sending BUY order for {lot} lots at {price}...")
print(f"SL: {sl_price} | TP: {tp_price}")

# 5. Send the order
result = mt5.order_send(request)

# 6. Print the result
if result.retcode == mt5.TRADE_RETCODE_DONE:
    print(f"✅ SUCCESS! Trade opened. Ticket # {result.order}")
else:
    print(f"❌ FAILED! Error code: {result.retcode} - {result.comment}")

mt5.shutdown()