import MetaTrader5 as mt5

def connect_mt5(path=None):
    if not mt5.initialize(path=path):
        return False
    return True

def open_trade(action, symbol, lots, sl_pips, tp_pips, path=None):
    if not connect_mt5(path):
        return {"status": "error", "message": "Failed to connect to MT5"}

    tick = mt5.symbol_info_tick(symbol)
    if tick is None:
        mt5.shutdown()
        return {"status": "error", "message": f"Symbol {symbol} not found"}

    point = mt5.symbol_info(symbol).point
    is_buy = action.upper() == "BUY"
    price = tick.ask if is_buy else tick.bid
    order_type = mt5.ORDER_TYPE_BUY if is_buy else mt5.ORDER_TYPE_SELL
    
    sl_price = price - (sl_pips * 10 * point) if is_buy else price + (sl_pips * 10 * point)
    tp_price = price + (tp_pips * 10 * point) if is_buy else price - (tp_pips * 10 * point)

    request = {
        "action": mt5.TRADE_ACTION_DEAL,
        "symbol": symbol,
        "volume": float(lots),
        "type": order_type,
        "price": price,
        "sl": sl_price,
        "tp": tp_price,
        "deviation": 20,
        "magic": 1000,
        "comment": "Executo",
        "type_time": mt5.ORDER_TIME_GTC,
        "type_filling": mt5.ORDER_FILLING_IOC,
    }

    result = mt5.order_send(request)
    mt5.shutdown()

    if result.retcode == mt5.TRADE_RETCODE_DONE:
        return {"status": "success", "ticket": result.order}
    else:
        return {"status": "error", "message": result.comment}

def close_all_trades(path=None):
    if not connect_mt5(path):
        return {"status": "error", "message": "Failed to connect to MT5"}

    positions = mt5.positions_get()
    if positions is None or len(positions) == 0:
        mt5.shutdown()
        return {"status": "success", "message": "No open trades to close"}

    closed_count = 0
    for pos in positions:
        tick = mt5.symbol_info_tick(pos.symbol)
        is_buy = pos.type == 0 
        close_price = tick.bid if is_buy else tick.ask
        close_type = mt5.ORDER_TYPE_SELL if is_buy else mt5.ORDER_TYPE_BUY

        request = {
            "action": mt5.TRADE_ACTION_DEAL,
            "symbol": pos.symbol,
            "volume": pos.volume,
            "type": close_type,
            "position": pos.ticket,
            "price": close_price,
            "deviation": 20,
            "magic": 1000,
            "comment": "Executo Close",
            "type_time": mt5.ORDER_TIME_GTC,
            "type_filling": mt5.ORDER_FILLING_IOC,
        }
        
        result = mt5.order_send(request)
        if result.retcode == mt5.TRADE_RETCODE_DONE:
            closed_count += 1

    mt5.shutdown()
    return {"status": "success", "closed_trades": closed_count}

def get_account_stats(path=None):
    if not connect_mt5(path):
        return None
    
    account = mt5.account_info()
    positions = mt5.positions_get()
    
    trades = []
    if positions:
        for pos in positions:
            trades.append({
                "ticket": pos.ticket,
                "symbol": pos.symbol,
                "type": "BUY" if pos.type == 0 else "SELL",
                "volume": pos.volume,
                "profit": pos.profit
            })
    
    mt5.shutdown()
    return {
        "balance": account.balance,
        "equity": account.equity,
        "profit": account.profit,
        "trades": trades
    }

# --- NEW FUNCTION ADDED HERE ---
def get_symbols(path=None):
    if not connect_mt5(path):
        return []
    
    symbols = mt5.symbols_get()
    if not symbols:
        mt5.shutdown()
        return []
        
    # Get all visible symbols and sort them alphabetically
    enabled_symbols = sorted([s.name for s in symbols if s.visible])
    mt5.shutdown()
    return enabled_symbols