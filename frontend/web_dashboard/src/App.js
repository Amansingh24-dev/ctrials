// src/App.js
import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Dashboard from './components/Dashboard';
import Analysis from './components/Analysis';
import Patients from './components/Patients';
import Trials from './components/Trials';
import History from './components/History';

const App = () => {
  return (
    <Router>
      <Routes>
        <Route path="/dashboard" element={<Dashboard />} />
        <Route path="/analysis" element={<Analysis />} />
        <Route path="/patients" element={<Patients />} />
        <Route path="/trials" element={<Trials />} />
        <Route path="/history" element={<History />} />
      </Routes>
    </Router>
  );
};

export default App;
