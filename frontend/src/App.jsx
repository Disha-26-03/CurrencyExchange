// import React, { useState } from 'react';
// import SignUp from './components/SignUp';
// import SignIn from './components/SignIn';
// import Dashboard from './components/Dashboard';
// import './App.css';

// function App() {
//   const [view, setView] = useState('signin'); // 'signin', 'signup', 'dashboard'
//   const [user, setUser] = useState(null);

//   const handleSignUpSuccess = (userData) => {
//     setUser(userData);
//     setView('dashboard');
//   };

//   const handleSignInSuccess = (userData) => {
//     setUser(userData);
//     setView('dashboard');
//   };

//   const handleLogout = () => {
//     setUser(null);
//     setView('signin');
//   };

//   return (
//     <div className="App">
//       <div style={{ backgroundColor: '#007bff', color: 'white', padding: '20px', textAlign: 'center' }}>
//         <h1>Currency Exchange & Analytics</h1>
//       </div>

//       {view === 'signin' && (
//         <div>
//           <SignIn onSuccess={handleSignInSuccess} />
//           <p style={{ textAlign: 'center' }}>
//             Don't have an account? <button onClick={() => setView('signup')} style={{ background: 'none', border: 'none', color: '#007bff', cursor: 'pointer', textDecoration: 'underline' }}>Sign Up</button>
//           </p>
//         </div>
//       )}

//       {view === 'signup' && (
//         <div>
//           <SignUp onSuccess={handleSignUpSuccess} />
//           <p style={{ textAlign: 'center' }}>
//             Already have an account? <button onClick={() => setView('signin')} style={{ background: 'none', border: 'none', color: '#007bff', cursor: 'pointer', textDecoration: 'underline' }}>Sign In</button>
//           </p>
//         </div>
//       )}

//       {view === 'dashboard' && user && (
//         <Dashboard user={user} onLogout={handleLogout} />
//       )}
//     </div>
//   );
// }

// export default App;


import React, { useState } from 'react';
import SignUp from './components/SignUp';
import SignIn from './components/SignIn';
import Dashboard from './components/Dashboard';
import './App.css';

function App() {
  const [view, setView] = useState('signin');
  const [user, setUser] = useState(null);

  const handleSignUpSuccess = (userData) => {
    setUser(userData);
    setView('dashboard');
  };

  const handleSignInSuccess = (userData) => {
    setUser(userData);
    setView('dashboard');
  };

  const handleLogout = () => {
    setUser(null);
    setView('signin');
  };

  return (
    <div className="App">
      {/* Header */}
      <div style={{ 
        background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)', 
        color: 'white', 
        padding: '30px 20px', 
        textAlign: 'center',
        boxShadow: '0 4px 6px rgba(0,0,0,0.1)'
      }}>
        <h1 style={{ margin: 0, fontSize: '2.5rem', fontWeight: '700' }}>💱 Currency Exchange</h1>
        <p style={{ margin: '10px 0 0 0', fontSize: '1.1rem', opacity: 0.9 }}>Transfer money globally with ease</p>
      </div>

      {view === 'signin' && (
        <div>
          <SignIn onSuccess={handleSignInSuccess} />
          <p style={{ textAlign: 'center', marginTop: '20px', fontSize: '0.95rem', color: '#666' }}>
            Don't have an account? 
            <button 
              onClick={() => setView('signup')} 
              style={{ 
                background: 'none', 
                border: 'none', 
                color: '#667eea', 
                cursor: 'pointer', 
                fontWeight: '600',
                marginLeft: '5px',
                fontSize: '0.95rem'
              }}
            >
              Create Account →
            </button>
          </p>
        </div>
      )}

      {view === 'signup' && (
        <div>
          <SignUp onSuccess={handleSignUpSuccess} />
          <p style={{ textAlign: 'center', marginTop: '20px', fontSize: '0.95rem', color: '#666' }}>
            Already have an account? 
            <button 
              onClick={() => setView('signin')} 
              style={{ 
                background: 'none', 
                border: 'none', 
                color: '#667eea', 
                cursor: 'pointer', 
                fontWeight: '600',
                marginLeft: '5px',
                fontSize: '0.95rem'
              }}
            >
              Sign In →
            </button>
          </p>
        </div>
      )}

      {view === 'dashboard' && user && (
        <Dashboard user={user} onLogout={handleLogout} />
      )}
    </div>
  );
}

export default App;
