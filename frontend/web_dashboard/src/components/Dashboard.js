// src/components/Dashboard.js
import React from 'react';
import LeftNav from './LeftNav';

const Dashboard = () => {
  return (
    <div className="dashboard">
      <LeftNav selectedIndex={0} onItemSelected={() => {}} />
      <main>
        <h1>Clinical Trial Eligibility Dashboard</h1>
        <div className="stats">
          <div className="stat-card">
            <h3>Total Patients</h3>
            <p>125</p>
          </div>
          <div className="stat-card">
            <h3>Active Trials</h3>
            <p>18</p>
          </div>
          <div className="stat-card">
            <h3>Checks Completed</h3>
            <p>342</p>
          </div>
          <div className="stat-card">
            <h3>Eligible Patients</h3>
            <p>89</p>
          </div>
        </div>
        <button className="new-check">New Eligibility Check</button>
      </main>
    </div>
  );
};

export default Dashboard;
