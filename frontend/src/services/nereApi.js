/**
 * NERE API Service
 * Frontend service layer for NERE module
 */

import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';

// ============================================================================
// PUBLIC API (for NERE Public Portal)
// ============================================================================

/**
 * Submit a new report
 * @param {Object} reportData - Report data
 * @returns {Promise} API response
 */
export const submitReport = async (reportData) => {
  try {
    const response = await axios.post(`${API_BASE_URL}/api/nere/report`, reportData);
    return response.data;
  } catch (error) {
    console.error('Error submitting report:', error);
    throw error;
  }
};

/**
 * Get public statistics
 * @returns {Promise} Stats data
 */
export const getPublicStats = async () => {
  try {
    const response = await axios.get(`${API_BASE_URL}/api/nere/stats`);
    return response.data;
  } catch (error) {
    console.error('Error fetching public stats:', error);
    throw error;
  }
};

/**
 * Get platform breakdown statistics
 * @returns {Promise} Platform data
 */
export const getPlatformBreakdown = async () => {
  try {
    const response = await axios.get(`${API_BASE_URL}/api/nere/stats/platforms`);
    return response.data;
  } catch (error) {
    console.error('Error fetching platform breakdown:', error);
    throw error;
  }
};

/**
 * Get weekly trend data
 * @returns {Promise} Trend data
 */
export const getWeeklyTrend = async () => {
  try {
    const response = await axios.get(`${API_BASE_URL}/api/nere/stats/trend`);
    return response.data;
  } catch (error) {
    console.error('Error fetching weekly trend:', error);
    throw error;
  }
};

/**
 * Get recent verified reports for live feed
 * @param {number} limit - Max number of reports
 * @returns {Promise} Recent reports
 */
export const getRecentReports = async (limit = 10) => {
  try {
    const response = await axios.get(`${API_BASE_URL}/api/nere/recent`, {
      params: { limit }
    });
    return response.data;
  } catch (error) {
    console.error('Error fetching recent reports:', error);
    throw error;
  }
};

/**
 * Get top reporters leaderboard
 * @param {number} limit - Max number of reporters
 * @returns {Promise} Leaderboard data
 */
export const getLeaderboard = async (limit = 10) => {
  try {
    const response = await axios.get(`${API_BASE_URL}/api/nere/leaderboard`, {
      params: { limit }
    });
    return response.data;
  } catch (error) {
    console.error('Error fetching leaderboard:', error);
    throw error;
  }
};

// ============================================================================
// ADMIN API (for Admin Dashboard)
// ============================================================================

/**
 * Get all reports (admin)
 * @param {string} status - Filter by status (pending, verified, rejected)
 * @param {number} limit - Max number of reports
 * @returns {Promise} Reports data
 */
export const getAllReports = async (status = null, limit = 50) => {
  try {
    const params = { limit };
    if (status) params.status = status;
    
    const response = await axios.get(`${API_BASE_URL}/api/nere/admin/reports`, { params });
    return response.data;
  } catch (error) {
    console.error('Error fetching all reports:', error);
    throw error;
  }
};

/**
 * Get report details (admin)
 * @param {string} reportId - Report ID
 * @returns {Promise} Report details
 */
export const getReportDetails = async (reportId) => {
  try {
    const response = await axios.get(`${API_BASE_URL}/api/nere/admin/reports/${reportId}`);
    return response.data;
  } catch (error) {
    console.error('Error fetching report details:', error);
    throw error;
  }
};

/**
 * Verify a report (admin)
 * @param {string} reportId - Report ID
 * @param {string} classification - Classification type
 * @param {string} verifiedBy - Admin name
 * @returns {Promise} Updated report
 */
export const verifyReport = async (reportId, classification, verifiedBy = 'Admin') => {
  try {
    const response = await axios.post(
      `${API_BASE_URL}/api/nere/admin/reports/${reportId}/verify`,
      { classification, verified_by: verifiedBy }
    );
    return response.data;
  } catch (error) {
    console.error('Error verifying report:', error);
    throw error;
  }
};

/**
 * Reject a report (admin)
 * @param {string} reportId - Report ID
 * @param {string} reason - Rejection reason
 * @returns {Promise} Updated report
 */
export const rejectReport = async (reportId, reason = null) => {
  try {
    const response = await axios.post(
      `${API_BASE_URL}/api/nere/admin/reports/${reportId}/reject`,
      { reason }
    );
    return response.data;
  } catch (error) {
    console.error('Error rejecting report:', error);
    throw error;
  }
};

/**
 * Get detailed admin statistics
 * @returns {Promise} Detailed stats
 */
export const getDetailedStats = async () => {
  try {
    const response = await axios.get(`${API_BASE_URL}/api/nere/admin/stats/detailed`);
    return response.data;
  } catch (error) {
    console.error('Error fetching detailed stats:', error);
    throw error;
  }
};

// ============================================================================
// UTILITY FUNCTIONS
// ============================================================================

/**
 * Format relative time
 * @param {string} timestamp - ISO timestamp
 * @returns {string} Relative time string
 */
export const formatRelativeTime = (timestamp) => {
  try {
    const now = new Date();
    const date = new Date(timestamp);
    const diffMs = now - date;
    const diffSecs = Math.floor(diffMs / 1000);
    const diffMins = Math.floor(diffSecs / 60);
    const diffHours = Math.floor(diffMins / 60);
    const diffDays = Math.floor(diffHours / 24);

    if (diffSecs < 60) return 'Baru saja';
    if (diffMins < 60) return `${diffMins}m`;
    if (diffHours < 24) return `${diffHours}h`;
    if (diffDays < 7) return `${diffDays}d`;
    
    return date.toLocaleDateString('id-ID');
  } catch (error) {
    return 'Unknown';
  }
};

/**
 * Format platform name
 * @param {string} platform - Platform ID
 * @returns {string} Formatted platform name
 */
export const formatPlatform = (platform) => {
  const platforms = {
    instagram: 'Instagram',
    tiktok: 'TikTok',
    facebook: 'Facebook',
    whatsapp: 'WhatsApp',
    telegram: 'Telegram',
    twitter: 'Twitter/X',
    other: 'Lainnya'
  };
  return platforms[platform] || platform;
};

/**
 * Get platform emoji
 * @param {string} platform - Platform ID
 * @returns {string} Platform emoji
 */
export const getPlatformEmoji = (platform) => {
  const emojis = {
    instagram: '📸',
    tiktok: '🎵',
    facebook: '👍',
    whatsapp: '💬',
    telegram: '✈️',
    twitter: '🐦',
    other: '🌐'
  };
  return emojis[platform] || '🌐';
};

/**
 * Get classification color
 * @param {string} classification - Classification type
 * @returns {string} Tailwind color classes
 */
export const getClassificationColor = (classification) => {
  const colors = {
    DIRECT_JUDOL: 'bg-red-500/20 text-red-400 border-red-500/30',
    DEFACE_FORWARD: 'bg-orange-500/20 text-orange-400 border-orange-500/30',
    SUSPECTED: 'bg-yellow-500/20 text-yellow-400 border-yellow-500/30',
    FALSE_POSITIVE: 'bg-gray-500/20 text-gray-400 border-gray-500/30'
  };
  return colors[classification] || colors.FALSE_POSITIVE;
};

/**
 * Get status color
 * @param {string} status - Report status
 * @returns {string} Tailwind color classes
 */
export const getStatusColor = (status) => {
  const colors = {
    pending: 'bg-yellow-500/20 text-yellow-400 border-yellow-500/30',
    verified: 'bg-green-500/20 text-green-400 border-green-500/30',
    rejected: 'bg-red-500/20 text-red-400 border-red-500/30'
  };
  return colors[status] || colors.pending;
};

/**
 * Validate URL format
 * @param {string} url - URL to validate
 * @returns {boolean} Is valid URL
 */
export const isValidUrl = (url) => {
  try {
    new URL(url);
    return true;
  } catch {
    return false;
  }
};

/**
 * Check if NERE API is available
 * @returns {Promise<boolean>} API availability
 */
export const checkNereHealth = async () => {
  try {
    const response = await axios.get(`${API_BASE_URL}/api/nere/health`);
    return response.data.status === 'healthy';
  } catch (error) {
    console.error('NERE health check failed:', error);
    return false;
  }
};

export default {
  // Public API
  submitReport,
  getPublicStats,
  getPlatformBreakdown,
  getWeeklyTrend,
  getRecentReports,
  getLeaderboard,
  
  // Admin API
  getAllReports,
  getReportDetails,
  verifyReport,
  rejectReport,
  getDetailedStats,
  
  // Utilities
  formatRelativeTime,
  formatPlatform,
  getPlatformEmoji,
  getClassificationColor,
  getStatusColor,
  isValidUrl,
  checkNereHealth
};
