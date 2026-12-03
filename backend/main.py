from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn
from trader import open_trade, close_all_trades, get_account_stats

app = FastAPI(title="Executo Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # UPDATED: Allows connections from your phone
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 👇 ADD YOUR MT5 PATHS HERE
ACCOUNTS = {
    "Account 1": None,  # None = your original MT5
    "Account 2": r"C:\MT5_Account2\terminal64.exe",
}

class TradeRequest(BaseModel):
    action: str
    symbol: str
    lots: float
    sl_pips: int
    tp_pips: int
    account: str = "Account 1"

@app.get("/accounts")
def get_accounts():
    return list(ACCOUNTS.keys())

@app.post("/trade")
def execute_trade(trade: TradeRequest):
    path = ACCOUNTS.get(trade.account)
    return open_trade(trade.action, trade.symbol, trade.lots, trade.sl_pips, trade.tp_pips, path)

@app.post("/close_all")
def close_all(account: str = "Account 1"):
    path = ACCOUNTS.get(account)
    return close_all_trades(path)

@app.get("/stats")
def stats(account: str = "Account 1"):
    path = ACCOUNTS.get(account)
    return get_account_stats(path)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000) # UPDATED: Listens on all network devices