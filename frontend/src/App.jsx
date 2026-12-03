import { useState, useEffect } from 'react'
import axios from 'axios'

// 👇 THIS LINE FIXES THE NGROK BLOCK
axios.defaults.headers.common['ngrok-skip-browser-warning'] = 'true';

const API_URL = 'https://applicant-compress-excuse.ngrok-free.dev'; 

function App() {
  const [account, setAccount] = useState('Account 1');
  const [accounts, setAccounts] = useState([]);
  const [symbols, setSymbols] = useState([]); // NEW: Store all pairs
  const [symbol, setSymbol] = useState('EURUSDm');
  const [lots, setLots] = useState('0.01');
  const [sl, setSl] = useState('20');
  const [tp, setTp] = useState('40');
  const [status, setStatus] = useState('Ready');
  const [stats, setStats] = useState(null);

  // Fetch accounts on load
  useEffect(() => {
    axios.get(`${API_URL}/accounts`).then(res => setAccounts(res.data)).catch(() => {});
  }, []);

  // NEW: Fetch all trading pairs on load
  useEffect(() => {
    axios.get(`${API_URL}/symbols`).then(res => setSymbols(res.data)).catch(() => {});
  }, []);

  // Fetch stats every 3 seconds
  useEffect(() => {
    const interval = setInterval(() => {
      axios.get(`${API_URL}/stats?account=${account}`).then(res => setStats(res.data)).catch(() => {});
    }, 3000);
    return () => clearInterval(interval);
  }, [account]);

  const sendTrade = async (action) => {
    setStatus('Executing...');
    try {
      const res = await axios.post(`${API_URL}/trade`, {
        action, symbol, lots: parseFloat(lots), sl_pips: parseInt(sl), tp_pips: parseInt(tp), account
      });
      setStatus(`✅ ${action} Success! Ticket: ${res.data.ticket}`);
    } catch (err) {
      setStatus(`❌ Error: ${err.response ? err.response.data.message : err.message}`);
    }
  };

  const closeAll = async () => {
    setStatus('Closing all...');
    try {
      const res = await axios.post(`${API_URL}/close_all?account=${account}`);
      setStatus(`✅ Closed ${res.data.closed_trades} trades!`);
    } catch (err) {
      setStatus(`❌ Error closing: ${err.message}`);
    }
  };

  return (
    <div style={{ padding: '30px', fontFamily: 'Arial, sans-serif', maxWidth: '800px', margin: '0 auto', background: '#f4f7f6', minHeight: '100vh' }}>
      <h1 style={{ color: '#1a1a1a', textAlign: 'center' }}>Executo Terminal</h1>
      
      <div style={{ marginBottom: '20px', textAlign: 'center' }}>
        <select value={account} onChange={e => setAccount(e.target.value)} style={{ ...inputStyle, width: '200px' }}>
          {accounts.map(a => <option key={a} value={a}>{a}</option>)}
        </select>
      </div>

      {stats && (
        <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr 1fr', gap: '15px', marginBottom: '30px' }}>
          <div style={cardStyle}><h3>Balance</h3><p>${stats.balance?.toFixed(2)}</p></div>
          <div style={cardStyle}><h3>Equity</h3><p>${stats.equity?.toFixed(2)}</p></div>
          <div style={cardStyle}><h3>Open Profit</h3><p style={{color: stats.profit >= 0 ? 'green' : 'red'}}>${stats.profit?.toFixed(2)}</p></div>
        </div>
      )}

      <div style={{ background: 'white', padding: '20px', borderRadius: '8px', boxShadow: '0 2px 5px rgba(0,0,0,0.1)' }}>
        <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr 1fr 1fr', gap: '10px', marginBottom: '20px' }}>
          
          {/* NEW: Dropdown for symbols instead of text input */}
          <select value={symbol} onChange={e => setSymbol(e.target.value)} style={inputStyle}>
            {symbols.length > 0 ? symbols.map(s => <option key={s} value={s}>{s}</option>) : <option>Loading pairs...</option>}
          </select>

          <input value={lots} onChange={e => setLots(e.target.value)} placeholder="Lots" style={inputStyle} />
          <input value={sl} onChange={e => setSl(e.target.value)} placeholder="SL (pips)" style={inputStyle} />
          <input value={tp} onChange={e => setTp(e.target.value)} placeholder="TP (pips)" style={inputStyle} />
        </div>

        <div style={{ display: 'flex', gap: '10px', justifyContent: 'center' }}>
          <button onClick={() => sendTrade('BUY')} style={{ ...btnStyle, background: '#28a745' }}>BUY</button>
          <button onClick={() => sendTrade('SELL')} style={{ ...btnStyle, background: '#dc3545' }}>SELL</button>
          <button onClick={closeAll} style={{ ...btnStyle, background: '#343a40' }}>CLOSE ALL</button>
        </div>
        <p style={{ textAlign: 'center', marginTop: '15px', fontWeight: 'bold', color: '#007bff' }}>{status}</p>
      </div>

      {stats && stats.trades && stats.trades.length > 0 && (
        <div style={{ marginTop: '30px', background: 'white', padding: '20px', borderRadius: '8px' }}>
          <h3>Open Trades ({stats.trades.length})</h3>
          {stats.trades.map(t => (
            <div key={t.ticket} style={{ display: 'flex', justifyContent: 'space-between', padding: '10px', borderBottom: '1px solid #eee' }}>
              <span>{t.symbol} ({t.type})</span>
              <span>{t.volume} Lots</span>
              <span style={{color: t.profit >= 0 ? 'green' : 'red'}}>${t.profit.toFixed(2)}</span>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}

const inputStyle = { padding: '12px', fontSize: '16px', border: '1px solid #ccc', borderRadius: '4px', width: '100%' };
const btnStyle = { padding: '12px 30px', fontSize: '16px', color: 'white', border: 'none', borderRadius: '4px', cursor: 'pointer', fontWeight: 'bold' };
const cardStyle = { background: 'white', padding: '20px', borderRadius: '8px', textAlign: 'center', boxShadow: '0 2px 5px rgba(0,0,0,0.1)' };

export default App