/**
 * API Service - Gambling Slayer GESE
 * Handles all API calls to backend
 */

import axios from 'axios';

// Base URL for API
const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

// Create axios instance
const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor
api.interceptors.request.use(
  (config) => {
    // Add any auth tokens here if needed
    // const token = localStorage.getItem('token');
    // if (token) {
    //   config.headers.Authorization = `Bearer ${token}`;
    // }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response) {
      // Server responded with error
      console.error('API Error:', error.response.data);
    } else if (error.request) {
      // Request made but no response
      console.error('Network Error:', error.message);
    }
    return Promise.reject(error);
  }
);

// ============================================================================
// API METHODS
// ============================================================================

// Root & Health
export const getRoot = () => api.get('/');
export const getHealth = () => api.get('/health');
export const getApiInfo = () => api.get('/api/info');

// Statistics
export const getStats = () => api.get('/api/stats');
export const getRecentDetections = (limit = 10) => 
  api.get('/api/detections/recent', { params: { limit } });

// GESE Module
export const triggerGeseScan = (data) => 
  api.post('/api/gese/scan', data);

export const getScanStatus = (scanId) => 
  api.get(`/api/gese/scan/${scanId}`);

export const getDetections = (params = {}) => 
  api.get('/api/gese/detections', { params });

export const getDetectionDetails = (detectionId) => 
  api.get(`/api/gese/detections/${detectionId}`);

export const exportDetections = (format = 'json', params = {}) => 
  api.get('/api/gese/export', { params: { format, ...params } });

// NERE Module
export const submitReport = (data) => 
  api.post('/api/nere/report', data);

export const getReportStatus = (reportId) => 
  api.get(`/api/nere/report/${reportId}`);

export const getNereStats = () => 
  api.get('/api/nere/stats');

// Dashboard
export const getDashboardSummary = () => 
  api.get('/api/dashboard/summary');

export const getDetectionTrends = (period = '7d') => 
  api.get('/api/dashboard/trends', { params: { period } });

export const getDetailedHealth = () => 
  api.get('/api/health/detailed');

// ============================================================================
// HELPER FUNCTIONS
// ============================================================================

/**
 * Poll scan status until complete
 * @param {string} scanId - Scan ID to poll
 * @param {function} onUpdate - Callback for each update
 * @param {number} interval - Polling interval in ms (default 3000)
 * @returns {Promise} - Resolves when scan is complete
 */
export const pollScanStatus = async (scanId, onUpdate, interval = 3000) => {
  let attempts = 0;
  const maxAttempts = 100; // Max 5 minutes at 3s interval

  const poll = async () => {
    try {
      const response = await getScanStatus(scanId);
      const status = response.data.status;

      // Call update callback
      if (onUpdate) onUpdate(response.data);

      // Check if complete
      if (status === 'completed' || status === 'failed') {
        return response.data;
      }

      // Check max attempts
      if (attempts >= maxAttempts) {
        throw new Error('Polling timeout: Scan took too long');
      }

      attempts++;

      // Wait and poll again
      await new Promise(resolve => setTimeout(resolve, interval));
      return poll();
    } catch (error) {
      console.error('Polling error:', error);
      throw error;
    }
  };

  return poll();
};

/**
 * Format detection classification
 */
export const formatClassification = (classification) => {
  const labels = {
    'DIRECT_JUDOL': '🔴 Direct Judol',
    'DEFACE_FORWARD': '⚠️ Deface Forward',
    'FALSE_POSITIVE': '⚪ False Positive',
    'SUSPECTED': '🟡 Suspected'
  };
  return labels[classification] || classification;
};

/**
 * Get severity color for classification
 */
export const getClassificationColor = (classification) => {
  const colors = {
    'DIRECT_JUDOL': 'text-red-500 bg-red-500/10 border-red-500/30',
    'DEFACE_FORWARD': 'text-orange-500 bg-orange-500/10 border-orange-500/30',
    'FALSE_POSITIVE': 'text-gray-500 bg-gray-500/10 border-gray-500/30',
    'SUSPECTED': 'text-yellow-500 bg-yellow-500/10 border-yellow-500/30'
  };
  return colors[classification] || 'text-gray-500 bg-gray-500/10 border-gray-500/30';
};

/**
 * Format date to relative time
 */
export const formatRelativeTime = (dateString) => {
  const date = new Date(dateString);
  const now = new Date();
  const diffMs = now - date;
  const diffMins = Math.floor(diffMs / 60000);
  const diffHours = Math.floor(diffMs / 3600000);
  const diffDays = Math.floor(diffMs / 86400000);

  if (diffMins < 1) return 'Just now';
  if (diffMins < 60) return `${diffMins}m ago`;
  if (diffHours < 24) return `${diffHours}h ago`;
  return `${diffDays}d ago`;
};

/**
 * Format confidence score with emoji
 */
export const formatConfidence = (score) => {
  if (score >= 90) return `🔴 ${score}%`;
  if (score >= 70) return `🟠 ${score}%`;
  if (score >= 50) return `🟡 ${score}%`;
  return `⚪ ${score}%`;
};

export default api;
