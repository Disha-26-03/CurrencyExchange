import React, { useState, useEffect } from 'react';
import { api } from '../services/api';

const Dashboard = ({ user, onLogout }) => {
  const [wallet, setWallet] = useState(user.wallets || {});
  const [convertForm, setConvertForm] = useState({
    from: 'USD',
    to: 'EUR',
    amount: ''
  });
  const [convertResult, setConvertResult] = useState(null);
  const [transferForm, setTransferForm] = useState({
    to_user_id: '',
    currency: 'USD',
    amount: ''
  });

  const loadWallet = async () => {
    try {
      const response = await api.getWallet(user.id);
      setWallet(response.data.wallets);
    } catch (err) {
      console.error('Failed to load wallet', err);
    }
  };

  const handleConvert = async (e) => {
    e.preventDefault();
    try {
      const response = await api.convertCurrency(convertForm);
      setConvertResult(response.data);
    } catch (err) {
      alert('Conversion failed');
    }
  };

  const handleTransfer = async (e) => {
    e.preventDefault();
    try {
      await api.transferMoney({
        from_user_id: user.id,
        ...transferForm
      });
      alert('Transfer successful!');
      loadWallet();
      setTransferForm({ to_user_id: '', currency: 'USD', amount: '' });
    } catch (err) {
      alert(err.response?.data?.error || 'Transfer failed');
    }
  };

  useEffect(() => {
    loadWallet();
  }, []);

  return (
    <div style={{ maxWidth: '800px', margin: '20px auto', padding: '20px' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '20px' }}>
        <h1>Welcome, {user.name}!</h1>
        <button onClick={onLogout} style={{ padding: '8px 16px', backgroundColor: '#dc3545', color: 'white', border: 'none', borderRadius: '4px', cursor: 'pointer' }}>
          Logout
        </button>
      </div>

      {/* Wallet Balance */}
      <div style={{ backgroundColor: '#f8f9fa', padding: '20px', borderRadius: '8px', marginBottom: '20px' }}>
        <h2>Your Wallets</h2>
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)', gap: '10px' }}>
          {Object.entries(wallet).map(([currency, balance]) => (
            <div key={currency} style={{ padding: '15px', backgroundColor: 'white', borderRadius: '4px', textAlign: 'center' }}>
              <div style={{ fontSize: '20px', fontWeight: 'bold' }}>{currency}</div>
              <div style={{ fontSize: '24px', color: '#28a745' }}>{balance.toFixed(2)}</div>
            </div>
          ))}
        </div>
      </div>

      {/* Currency Conversion */}
      <div style={{ backgroundColor: '#fff', padding: '20px', borderRadius: '8px', marginBottom: '20px', border: '1px solid #ddd' }}>
        <h2>Currency Conversion</h2>
        <form onSubmit={handleConvert}>
          <div style={{ display: 'flex', gap: '10px', marginBottom: '15px' }}>
            <select value={convertForm.from} onChange={(e) => setConvertForm({ ...convertForm, from: e.target.value })} style={{ padding: '8px', flex: 1 }}>
              <option value="USD">USD</option>
              <option value="EUR">EUR</option>
              <option value="GBP">GBP</option>
              <option value="INR">INR</option>
            </select>
            <span style={{ padding: '8px' }}>to</span>
            <select value={convertForm.to} onChange={(e) => setConvertForm({ ...convertForm, to: e.target.value })} style={{ padding: '8px', flex: 1 }}>
              <option value="USD">USD</option>
              <option value="EUR">EUR</option>
              <option value="GBP">GBP</option>
              <option value="INR">INR</option>
            </select>
            <input
              type="number"
              placeholder="Amount"
              value={convertForm.amount}
              onChange={(e) => setConvertForm({ ...convertForm, amount: e.target.value })}
              style={{ padding: '8px', flex: 1 }}
            />
            <button type="submit" style={{ padding: '8px 16px', backgroundColor: '#007bff', color: 'white', border: 'none', borderRadius: '4px' }}>
              Convert
            </button>
          </div>
        </form>
        {convertResult && (
          <div style={{ padding: '15px', backgroundColor: '#d4edda', borderRadius: '4px' }}>
            <strong>{convertResult.original_amount} {convertResult.from}</strong> = <strong>{convertResult.converted_amount} {convertResult.to}</strong>
            <br />
            <small>Rate: {convertResult.exchange_rate}</small>
          </div>
        )}
      </div>

      {/* Transfer Money */}
      <div style={{ backgroundColor: '#fff', padding: '20px', borderRadius: '8px', border: '1px solid #ddd' }}>
        <h2>Transfer Money</h2>
        <form onSubmit={handleTransfer}>
          <div style={{ marginBottom: '15px' }}>
            <label style={{ display: 'block', marginBottom: '5px' }}>To User ID:</label>
            <input
              type="number"
              value={transferForm.to_user_id}
              onChange={(e) => setTransferForm({ ...transferForm, to_user_id: e.target.value })}
              required
              style={{ width: '100%', padding: '8px', border: '1px solid #ddd', borderRadius: '4px' }}
            />
          </div>
          <div style={{ marginBottom: '15px' }}>
            <label style={{ display: 'block', marginBottom: '5px' }}>Currency:</label>
            <select value={transferForm.currency} onChange={(e) => setTransferForm({ ...transferForm, currency: e.target.value })} style={{ width: '100%', padding: '8px' }}>
              <option value="USD">USD</option>
              <option value="EUR">EUR</option>
              <option value="GBP">GBP</option>
              <option value="INR">INR</option>
            </select>
          </div>
          <div style={{ marginBottom: '15px' }}>
            <label style={{ display: 'block', marginBottom: '5px' }}>Amount:</label>
            <input
              type="number"
              value={transferForm.amount}
              onChange={(e) => setTransferForm({ ...transferForm, amount: e.target.value })}
              required
              style={{ width: '100%', padding: '8px', border: '1px solid #ddd', borderRadius: '4px' }}
            />
          </div>
          <button type="submit" style={{ width: '100%', padding: '10px', backgroundColor: '#28a745', color: 'white', border: 'none', borderRadius: '4px', cursor: 'pointer' }}>
            Transfer
          </button>
        </form>
      </div>
    </div>
  );
};

export default Dashboard;