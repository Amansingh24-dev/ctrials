// src/services/apiService.js
const API_BASE = 'http://localhost:8000/api';

export const checkEligibility = async (patientPdf, trialPdf, userId) => {
  const formData = new FormData();
  formData.append('patient_pdf', patientPdf);
  formData.append('trial_pdf', trialPdf);
  formData.append('user_id', userId);

  const response = await fetch(`${API_BASE}/eligibility/check`, {
    method: 'POST',
    body: formData,
  });

  if (!response.ok) {
    throw new Error('Failed to check eligibility');
  }

  return response.json();
};

export const getCheckHistory = async (userId) => {
  const response = await fetch(`${API_BASE}/eligibility/history/${userId}`);
  if (!response.ok) {
    throw new Error('Failed to get history');
  }
  return response.json();
};
