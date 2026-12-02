/**
 * NERE Admin Module - Report Management & Moderation
 * For Admin Dashboard to view, verify, and reject reports
 */

import React, { useState, useEffect } from 'react';
import { 
  Users, CheckCircle, XCircle, Clock, Eye, Filter,
  AlertTriangle, TrendingUp, RefreshCw, FileText,
  Shield, Loader, Search, Download
} from 'lucide-react';

// Import NERE API service
import {
  getAllReports,
  getReportDetails,
  verifyReport,
  rejectReport,
  getDetailedStats,
  formatRelativeTime,
  getPlatformEmoji,
  getClassificationColor,
  getStatusColor
} from '../services/nereApi';

const NEREAdminModule = () => {
  // State management
  const [reports, setReports] = useState([]);
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);
  const [selectedReport, setSelectedReport] = useState(null);
  const [filter, setFilter] = useState('all'); // all, pending, verified, rejected
  const [searchQuery, setSearchQuery] = useState('');
  const [actionLoading, setActionLoading] = useState(false);

  // Fetch data on mount and filter change
  useEffect(() => {
    fetchData();
  }, [filter]);

  // Fetch all data
  const fetchData = async () => {
    try {
      setLoading(true);
      
      // Fetch reports based on filter
      const statusFilter = filter === 'all' ? null : filter;
      const [reportsRes, statsRes] = await Promise.all([
        getAllReports(statusFilter, 100),
        getDetailedStats()
      ]);

      if (reportsRes.success) {
        setReports(reportsRes.data || []);
      }

      if (statsRes.success) {
        setStats(statsRes.data);
      }
    } catch (error) {
      console.error('Error fetching admin data:', error);
      alert('Gagal memuat data. Pastikan backend berjalan.');
    } finally {
      setLoading(false);
    }
  };

  // View report details
  const handleViewDetails = async (reportId) => {
    try {
      const response = await getReportDetails(reportId);
      if (response.success) {
        setSelectedReport(response.data);
      }
    } catch (error) {
      console.error('Error fetching report details:', error);
      alert('Gagal memuat detail laporan');
    }
  };

  // Verify a report
  const handleVerify = async (reportId, classification) => {
    if (!classification) {
      alert('Pilih klasifikasi terlebih dahulu');
      return;
    }

    try {
      setActionLoading(true);
      const response = await verifyReport(reportId, classification, 'Admin');
      
      if (response.success) {
        alert('Laporan berhasil diverifikasi!');
        setSelectedReport(null);
        fetchData(); // Refresh data
      }
    } catch (error) {
      console.error('Error verifying report:', error);
      alert('Gagal memverifikasi laporan');
    } finally {
      setActionLoading(false);
    }
  };

  // Reject a report
  const handleReject = async (reportId) => {
    const reason = prompt('Alasan penolakan (opsional):');
    
    try {
      setActionLoading(true);
      const response = await rejectReport(reportId, reason);
      
      if (response.success) {
        alert('Laporan ditolak');
        setSelectedReport(null);
        fetchData(); // Refresh data
      }
    } catch (error) {
      console.error('Error rejecting report:', error);
      alert('Gagal menolak laporan');
    } finally {
      setActionLoading(false);
    }
  };

  // Filter reports by search query
  const filteredReports = reports.filter(report => 
    report.url?.toLowerCase().includes(searchQuery.toLowerCase()) ||
    report.description?.toLowerCase().includes(searchQuery.toLowerCase()) ||
    report.username?.toLowerCase().includes(searchQuery.toLowerCase())
  );

  return (
    <div className="space-y-6">
      {/* ============================================ */}
      {/* HEADER */}
      {/* ============================================ */}
      <div className="bg-gradient-to-br from-rose-900/30 to-gray-900 rounded-2xl border border-rose-500/30 p-6">
        <div className="flex items-center gap-3 mb-6">
          <div className="p-3 rounded-xl bg-rose-500">
            <Users className="w-6 h-6 text-white" />
          </div>
          <div>
            <h2 className="text-2xl font-bold text-white">NERE Admin Dashboard</h2>
            <p className="text-gray-400">Network Evidence Reporting - Moderation Interface</p>
          </div>
        </div>

        {/* Stats Overview */}
        {stats && (
          <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
            {[
              { 
                label: 'Total Reports', 
                value: stats.overview?.total_reports || 0, 
                icon: FileText, 
                color: 'from-blue-500 to-blue-700' 
              },
              { 
                label: 'Pending', 
                value: stats.overview?.pending_verification || 0, 
                icon: Clock, 
                color: 'from-yellow-500 to-yellow-700' 
              },
              { 
                label: 'Verified', 
                value: stats.overview?.verified_judol || 0, 
                icon: CheckCircle, 
                color: 'from-green-500 to-green-700' 
              },
              { 
                label: 'Rejected', 
                value: stats.overview?.rejected || 0, 
                icon: XCircle, 
                color: 'from-red-500 to-red-700' 
              },
            ].map((stat, idx) => (
              <div 
                key={idx} 
                className="bg-gray-800/50 rounded-xl p-4 border border-gray-700"
              >
                <div className="flex items-center justify-between mb-2">
                  <p className="text-gray-400 text-xs font-semibold">{stat.label}</p>
                  <div className={`p-2 rounded-lg bg-gradient-to-br ${stat.color}`}>
                    <stat.icon className="w-3 h-3 text-white" />
                  </div>
                </div>
                <p className="text-2xl font-bold text-white">{stat.value}</p>
              </div>
            ))}
          </div>
        )}
      </div>

      {/* ============================================ */}
      {/* FILTERS & SEARCH */}
      {/* ============================================ */}
      <div className="flex flex-col sm:flex-row gap-4">
        {/* Search Bar */}
        <div className="flex-1 relative">
          <Search className="absolute left-4 top-1/2 -translate-y-1/2 w-5 h-5 text-gray-400" />
          <input
            type="text"
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            placeholder="Search by URL, description, or username..."
            className="w-full bg-gray-800 border border-gray-700 rounded-xl pl-12 pr-4 py-3 text-white placeholder-gray-500 focus:outline-none focus:border-rose-500"
          />
        </div>

        {/* Status Filter */}
        <div className="flex gap-2">
          {[
            { id: 'all', label: 'All', icon: FileText },
            { id: 'pending', label: 'Pending', icon: Clock },
            { id: 'verified', label: 'Verified', icon: CheckCircle },
            { id: 'rejected', label: 'Rejected', icon: XCircle },
          ].map((f) => (
            <button
              key={f.id}
              onClick={() => setFilter(f.id)}
              className={`px-4 py-2 rounded-lg font-semibold text-sm transition-all flex items-center gap-2 ${
                filter === f.id
                  ? 'bg-rose-600 text-white'
                  : 'bg-gray-800 text-gray-400 hover:bg-gray-700 hover:text-white'
              }`}
            >
              <f.icon className="w-4 h-4" />
              {f.label}
            </button>
          ))}
        </div>

        {/* Refresh Button */}
        <button
          onClick={fetchData}
          className="px-4 py-3 bg-gray-800 hover:bg-gray-700 rounded-xl transition-colors"
          title="Refresh"
        >
          <RefreshCw className="w-5 h-5 text-white" />
        </button>
      </div>

      {/* ============================================ */}
      {/* REPORTS TABLE */}
      {/* ============================================ */}
      <div className="bg-gradient-to-br from-gray-900 to-gray-800 rounded-2xl border border-gray-700 overflow-hidden">
        <div className="p-6 border-b border-gray-700">
          <h3 className="text-xl font-bold text-white flex items-center gap-2">
            <Shield className="w-5 h-5 text-rose-400" />
            Reports Management
          </h3>
        </div>

        {loading ? (
          <div className="p-12 text-center">
            <Loader className="w-8 h-8 text-rose-500 animate-spin mx-auto mb-4" />
            <p className="text-gray-400">Loading reports...</p>
          </div>
        ) : filteredReports.length === 0 ? (
          <div className="p-12 text-center">
            <FileText className="w-12 h-12 text-gray-600 mx-auto mb-4" />
            <p className="text-gray-400">No reports found</p>
            <p className="text-gray-500 text-sm mt-2">Try adjusting your filters</p>
          </div>
        ) : (
          <div className="overflow-x-auto">
            <table className="w-full">
              <thead className="bg-gray-800/50">
                <tr>
                  <th className="px-6 py-3 text-left text-xs font-semibold text-gray-400 uppercase">Report ID</th>
                  <th className="px-6 py-3 text-left text-xs font-semibold text-gray-400 uppercase">Platform</th>
                  <th className="px-6 py-3 text-left text-xs font-semibold text-gray-400 uppercase">URL</th>
                  <th className="px-6 py-3 text-left text-xs font-semibold text-gray-400 uppercase">Status</th>
                  <th className="px-6 py-3 text-left text-xs font-semibold text-gray-400 uppercase">Reporter</th>
                  <th className="px-6 py-3 text-left text-xs font-semibold text-gray-400 uppercase">Submitted</th>
                  <th className="px-6 py-3 text-left text-xs font-semibold text-gray-400 uppercase">Actions</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-gray-700/50">
                {filteredReports.map((report) => (
                  <tr key={report.id} className="hover:bg-gray-800/30 transition-colors">
                    <td className="px-6 py-4">
                      <span className="text-white font-mono text-sm font-bold">{report.id}</span>
                    </td>
                    <td className="px-6 py-4">
                      <div className="flex items-center gap-2">
                        <span className="text-xl">{getPlatformEmoji(report.platform)}</span>
                        <span className="text-white text-sm capitalize">{report.platform}</span>
                      </div>
                    </td>
                    <td className="px-6 py-4">
                      <p className="text-white text-sm truncate max-w-xs">{report.url}</p>
                      <p className="text-gray-500 text-xs truncate max-w-xs mt-1">{report.description}</p>
                    </td>
                    <td className="px-6 py-4">
                      <span className={`px-3 py-1 rounded-full text-xs font-semibold border ${getStatusColor(report.status)}`}>
                        {report.status.toUpperCase()}
                      </span>
                    </td>
                    <td className="px-6 py-4">
                      <span className="text-gray-400 text-sm">{report.reporter_name}</span>
                    </td>
                    <td className="px-6 py-4">
                      <div className="flex items-center gap-2 text-gray-400 text-sm">
                        <Clock className="w-4 h-4" />
                        {formatRelativeTime(report.created_at)}
                      </div>
                    </td>
                    <td className="px-6 py-4">
                      <button
                        onClick={() => handleViewDetails(report.id)}
                        className="px-3 py-1 bg-rose-600 hover:bg-rose-700 rounded-lg text-white text-sm font-semibold transition-colors flex items-center gap-1"
                      >
                        <Eye className="w-4 h-4" />
                        View
                      </button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>

      {/* ============================================ */}
      {/* REPORT DETAILS MODAL */}
      {/* ============================================ */}
      {selectedReport && (
        <div className="fixed inset-0 bg-black/80 backdrop-blur-sm z-50 flex items-center justify-center p-6">
          <div className="bg-gray-900 rounded-2xl border border-gray-700 max-w-4xl w-full max-h-[90vh] overflow-y-auto">
            {/* Header */}
            <div className="p-6 border-b border-gray-700 flex items-center justify-between sticky top-0 bg-gray-900 z-10">
              <h3 className="text-xl font-bold text-white">Report Details</h3>
              <button
                onClick={() => setSelectedReport(null)}
                className="p-2 hover:bg-gray-800 rounded-lg transition-colors"
              >
                <XCircle className="w-6 h-6 text-gray-400" />
              </button>
            </div>

            {/* Body */}
            <div className="p-6 space-y-6">
              {/* Report ID & Status */}
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-gray-400 text-sm mb-1">Report ID</p>
                  <p className="text-white font-mono text-2xl font-bold">{selectedReport.id}</p>
                </div>
                <span className={`px-4 py-2 rounded-full text-sm font-semibold border ${getStatusColor(selectedReport.status)}`}>
                  {selectedReport.status.toUpperCase()}
                </span>
              </div>

              {/* Platform & Content Type */}
              <div className="grid grid-cols-2 gap-4">
                <div>
                  <label className="text-gray-400 text-sm font-semibold mb-2 block">Platform</label>
                  <div className="flex items-center gap-2 bg-gray-800 rounded-lg p-3">
                    <span className="text-2xl">{getPlatformEmoji(selectedReport.platform)}</span>
                    <span className="text-white font-semibold capitalize">{selectedReport.platform}</span>
                  </div>
                </div>
                <div>
                  <label className="text-gray-400 text-sm font-semibold mb-2 block">Content Type</label>
                  <p className="text-white bg-gray-800 rounded-lg p-3 capitalize">{selectedReport.content_type}</p>
                </div>
              </div>

              {/* URL */}
              <div>
                <label className="text-gray-400 text-sm font-semibold mb-2 block">URL</label>
                <div className="bg-gray-800 rounded-lg p-3 break-all">
                  <a href={selectedReport.url} target="_blank" rel="noopener noreferrer" className="text-rose-400 hover:text-rose-300 underline">
                    {selectedReport.url}
                  </a>
                </div>
              </div>

              {/* Username */}
              {selectedReport.username && (
                <div>
                  <label className="text-gray-400 text-sm font-semibold mb-2 block">Username / Account</label>
                  <p className="text-white bg-gray-800 rounded-lg p-3">{selectedReport.username}</p>
                </div>
              )}

              {/* Description */}
              <div>
                <label className="text-gray-400 text-sm font-semibold mb-2 block">Description</label>
                <p className="text-white bg-gray-800 rounded-lg p-4 leading-relaxed">{selectedReport.description}</p>
              </div>

              {/* Reporter Info */}
              <div className="grid grid-cols-2 gap-4">
                <div>
                  <label className="text-gray-400 text-sm font-semibold mb-2 block">Reporter</label>
                  <p className="text-white bg-gray-800 rounded-lg p-3">{selectedReport.reporter_name}</p>
                </div>
                <div>
                  <label className="text-gray-400 text-sm font-semibold mb-2 block">Submitted</label>
                  <p className="text-white bg-gray-800 rounded-lg p-3">
                    {new Date(selectedReport.created_at).toLocaleString('id-ID')}
                  </p>
                </div>
              </div>

              {/* Verification Info (if verified) */}
              {selectedReport.status === 'verified' && (
                <div className="bg-green-500/10 border border-green-500/30 rounded-xl p-4">
                  <div className="flex items-center gap-2 mb-3">
                    <CheckCircle className="w-5 h-5 text-green-500" />
                    <p className="text-green-400 font-semibold">Verified Report</p>
                  </div>
                  <div className="grid grid-cols-2 gap-4">
                    <div>
                      <p className="text-gray-400 text-sm mb-1">Classification</p>
                      <span className={`px-3 py-1 rounded-full text-xs font-semibold border ${getClassificationColor(selectedReport.classification)}`}>
                        {selectedReport.classification}
                      </span>
                    </div>
                    <div>
                      <p className="text-gray-400 text-sm mb-1">Verified By</p>
                      <p className="text-white">{selectedReport.verified_by}</p>
                    </div>
                  </div>
                </div>
              )}

              {/* Rejection Info (if rejected) */}
              {selectedReport.status === 'rejected' && selectedReport.rejection_reason && (
                <div className="bg-red-500/10 border border-red-500/30 rounded-xl p-4">
                  <div className="flex items-center gap-2 mb-2">
                    <XCircle className="w-5 h-5 text-red-500" />
                    <p className="text-red-400 font-semibold">Rejection Reason</p>
                  </div>
                  <p className="text-white">{selectedReport.rejection_reason}</p>
                </div>
              )}
            </div>

            {/* Actions Footer (only for pending reports) */}
            {selectedReport.status === 'pending' && (
              <div className="p-6 border-t border-gray-700 bg-gray-800/50 space-y-4">
                <div>
                  <label className="text-gray-400 text-sm font-semibold mb-2 block">Classify as:</label>
                  <div className="grid grid-cols-3 gap-3">
                    {[
                      { value: 'DIRECT_JUDOL', label: 'Direct Judol', color: 'red' },
                      { value: 'DEFACE_FORWARD', label: 'Deface Forward', color: 'orange' },
                      { value: 'SUSPECTED', label: 'Suspected', color: 'yellow' },
                    ].map((cls) => (
                      <button
                        key={cls.value}
                        onClick={() => handleVerify(selectedReport.id, cls.value)}
                        disabled={actionLoading}
                        className={`px-4 py-3 rounded-xl font-semibold transition-all ${
                          actionLoading ? 'opacity-50 cursor-not-allowed' : ''
                        } bg-${cls.color}-600 hover:bg-${cls.color}-700 text-white`}
                      >
                        {cls.label}
                      </button>
                    ))}
                  </div>
                </div>

                <div className="flex gap-3">
                  <button
                    onClick={() => handleReject(selectedReport.id)}
                    disabled={actionLoading}
                    className="flex-1 bg-red-600 hover:bg-red-700 text-white font-semibold py-3 rounded-xl transition-all disabled:opacity-50 disabled:cursor-not-allowed flex items-center justify-center gap-2"
                  >
                    <XCircle className="w-5 h-5" />
                    Reject Report
                  </button>
                  <button
                    onClick={() => setSelectedReport(null)}
                    className="px-6 bg-gray-700 hover:bg-gray-600 text-white font-semibold py-3 rounded-xl transition-all"
                  >
                    Close
                  </button>
                </div>
              </div>
            )}

            {/* View Only Footer (for verified/rejected) */}
            {selectedReport.status !== 'pending' && (
              <div className="p-6 border-t border-gray-700 bg-gray-800/50">
                <button
                  onClick={() => setSelectedReport(null)}
                  className="w-full bg-gray-700 hover:bg-gray-600 text-white font-semibold py-3 rounded-xl transition-all"
                >
                  Close
                </button>
              </div>
            )}
          </div>
        </div>
      )}
    </div>
  );
};

export default NEREAdminModule;
