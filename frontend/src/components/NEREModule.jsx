/**
 * NERE Module - Network Evidence Reporting Engine
 * Public reporting interface (#BERANTAS JUDOL)
 */

import React, { useState, useEffect } from 'react';
import { 
  Users, Send, CheckCircle, Clock, AlertTriangle, 
  FileText, Mail, Link as LinkIcon, Upload, TrendingUp
} from 'lucide-react';
import {
  submitReport,
  getReportStatus,
  getNereStats,
  formatRelativeTime
} from '../services/api';

const NEREModule = () => {
  const [formData, setFormData] = useState({
    url: '',
    description: '',
    reporter_name: '',
    reporter_email: '',
    evidence_type: 'url'
  });
  const [submitting, setSubmitting] = useState(false);
  const [submitted, setSubmitted] = useState(false);
  const [reportId, setReportId] = useState(null);
  const [stats, setStats] = useState(null);
  const [errors, setErrors] = useState({});

  // Fetch stats on mount
  useEffect(() => {
    fetchStats();
  }, []);

  const fetchStats = async () => {
    try {
      const response = await getNereStats();
      setStats(response.data);
    } catch (error) {
      console.error('Error fetching stats:', error);
    }
  };

  // Validate form
  const validateForm = () => {
    const newErrors = {};

    if (!formData.url.trim()) {
      newErrors.url = 'URL is required';
    } else if (!formData.url.startsWith('http')) {
      newErrors.url = 'URL must start with http:// or https://';
    }

    if (!formData.description.trim()) {
      newErrors.description = 'Description is required';
    } else if (formData.description.length < 20) {
      newErrors.description = 'Description must be at least 20 characters';
    }

    if (formData.reporter_email && !formData.reporter_email.includes('@')) {
      newErrors.reporter_email = 'Invalid email format';
    }

    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  // Handle submit
  const handleSubmit = async (e) => {
    e.preventDefault();

    if (!validateForm()) {
      return;
    }

    try {
      setSubmitting(true);
      const response = await submitReport(formData);
      
      setReportId(response.data.report_id);
      setSubmitted(true);
      
      // Refresh stats
      fetchStats();
      
      // Reset form
      setFormData({
        url: '',
        description: '',
        reporter_name: '',
        reporter_email: '',
        evidence_type: 'url'
      });
      setErrors({});
    } catch (error) {
      console.error('Error submitting report:', error);
      alert('Failed to submit report. Please try again.');
    } finally {
      setSubmitting(false);
    }
  };

  // Handle input change
  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value
    }));
    // Clear error for this field
    if (errors[name]) {
      setErrors(prev => {
        const newErrors = { ...prev };
        delete newErrors[name];
        return newErrors;
      });
    }
  };

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="bg-gradient-to-br from-rose-900/30 to-gray-900 rounded-2xl border border-rose-500/30 p-6">
        <div className="flex items-center gap-3 mb-4">
          <div className="p-3 rounded-xl bg-rose-500">
            <Users className="w-6 h-6 text-white" />
          </div>
          <div>
            <h2 className="text-2xl font-bold text-white">Public Reporting Platform</h2>
            <p className="text-gray-400">#BERANTAS JUDOL - Laporkan situs judol yang kamu temukan</p>
          </div>
        </div>

        {/* Stats Bar */}
        {stats && (
          <div className="grid grid-cols-4 gap-4 mt-6">
            {[
              { label: 'Total Reports', value: stats.total_reports, icon: FileText, color: 'from-blue-500 to-blue-700' },
              { label: 'Verified Judol', value: stats.verified_judol, icon: CheckCircle, color: 'from-green-500 to-green-700' },
              { label: 'Pending', value: stats.pending_verification, icon: Clock, color: 'from-yellow-500 to-yellow-700' },
              { label: 'Top Reporters', value: stats.top_reporters?.length || 0, icon: TrendingUp, color: 'from-purple-500 to-purple-700' },
            ].map((stat, idx) => (
              <div key={idx} className="bg-gray-800/50 rounded-xl p-4 border border-gray-700">
                <div className="flex items-center justify-between mb-2">
                  <p className="text-gray-400 text-xs">{stat.label}</p>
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

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Report Form */}
        <div className="bg-gradient-to-br from-gray-900 to-gray-800 rounded-2xl border border-gray-700 p-6">
          <h3 className="text-xl font-bold text-white mb-6 flex items-center gap-2">
            <AlertTriangle className="w-5 h-5 text-rose-400" />
            Laporkan Situs Judol
          </h3>

          {submitted ? (
            <div className="text-center py-12">
              <div className="inline-block p-4 bg-green-500/20 rounded-full mb-4">
                <CheckCircle className="w-12 h-12 text-green-500" />
              </div>
              <h4 className="text-xl font-bold text-white mb-2">Laporan Berhasil Dikirim!</h4>
              <p className="text-gray-400 mb-4">
                Report ID: <span className="text-white font-mono">{reportId}</span>
              </p>
              <p className="text-gray-400 mb-6">
                Tim kami akan memverifikasi laporan Anda dalam 24-48 jam.
                Terima kasih atas kontribusi Anda!
              </p>
              <button
                onClick={() => setSubmitted(false)}
                className="bg-rose-600 hover:bg-rose-700 text-white font-semibold px-6 py-3 rounded-xl transition-colors"
              >
                Laporkan Lagi
              </button>
            </div>
          ) : (
            <form onSubmit={handleSubmit} className="space-y-4">
              {/* URL Input */}
              <div>
                <label className="block text-gray-400 text-sm font-semibold mb-2">
                  URL Situs Judol *
                </label>
                <div className="relative">
                  <LinkIcon className="absolute left-3 top-1/2 -translate-y-1/2 w-5 h-5 text-gray-400" />
                  <input
                    type="text"
                    name="url"
                    value={formData.url}
                    onChange={handleChange}
                    placeholder="https://example-judol.com"
                    className={`w-full bg-gray-800 border ${errors.url ? 'border-red-500' : 'border-gray-700'} rounded-xl pl-11 pr-4 py-3 text-white placeholder-gray-500 focus:outline-none focus:border-rose-500 transition-colors`}
                  />
                </div>
                {errors.url && (
                  <p className="text-red-500 text-xs mt-1">{errors.url}</p>
                )}
              </div>

              {/* Evidence Type */}
              <div>
                <label className="block text-gray-400 text-sm font-semibold mb-2">
                  Jenis Bukti
                </label>
                <select
                  name="evidence_type"
                  value={formData.evidence_type}
                  onChange={handleChange}
                  className="w-full bg-gray-800 border border-gray-700 rounded-xl px-4 py-3 text-white focus:outline-none focus:border-rose-500 transition-colors"
                >
                  <option value="url">URL / Link</option>
                  <option value="screenshot">Screenshot</option>
                  <option value="transaction">Bukti Transaksi</option>
                  <option value="other">Lainnya</option>
                </select>
              </div>

              {/* Description */}
              <div>
                <label className="block text-gray-400 text-sm font-semibold mb-2">
                  Deskripsi / Detail *
                </label>
                <textarea
                  name="description"
                  value={formData.description}
                  onChange={handleChange}
                  placeholder="Jelaskan apa yang kamu temukan (min. 20 karakter)..."
                  rows={4}
                  className={`w-full bg-gray-800 border ${errors.description ? 'border-red-500' : 'border-gray-700'} rounded-xl px-4 py-3 text-white placeholder-gray-500 focus:outline-none focus:border-rose-500 transition-colors resize-none`}
                />
                {errors.description && (
                  <p className="text-red-500 text-xs mt-1">{errors.description}</p>
                )}
              </div>

              {/* Reporter Info (Optional) */}
              <div className="grid grid-cols-2 gap-4">
                <div>
                  <label className="block text-gray-400 text-sm font-semibold mb-2">
                    Nama (Opsional)
                  </label>
                  <input
                    type="text"
                    name="reporter_name"
                    value={formData.reporter_name}
                    onChange={handleChange}
                    placeholder="Anonymous"
                    className="w-full bg-gray-800 border border-gray-700 rounded-xl px-4 py-3 text-white placeholder-gray-500 focus:outline-none focus:border-rose-500 transition-colors"
                  />
                </div>
                <div>
                  <label className="block text-gray-400 text-sm font-semibold mb-2">
                    Email (Opsional)
                  </label>
                  <input
                    type="email"
                    name="reporter_email"
                    value={formData.reporter_email}
                    onChange={handleChange}
                    placeholder="email@example.com"
                    className={`w-full bg-gray-800 border ${errors.reporter_email ? 'border-red-500' : 'border-gray-700'} rounded-xl px-4 py-3 text-white placeholder-gray-500 focus:outline-none focus:border-rose-500 transition-colors`}
                  />
                  {errors.reporter_email && (
                    <p className="text-red-500 text-xs mt-1">{errors.reporter_email}</p>
                  )}
                </div>
              </div>

              {/* Privacy Notice */}
              <div className="bg-blue-500/10 border border-blue-500/30 rounded-xl p-4">
                <p className="text-blue-400 text-sm">
                  🔒 <strong>Privasi Terjaga:</strong> Laporan bersifat anonim. Email hanya digunakan untuk notifikasi verifikasi.
                </p>
              </div>

              {/* Submit Button */}
              <button
                type="submit"
                disabled={submitting}
                className={`w-full py-3 rounded-xl font-semibold transition-all flex items-center justify-center gap-2 ${
                  submitting
                    ? 'bg-gray-700 text-gray-400 cursor-not-allowed'
                    : 'bg-gradient-to-r from-rose-600 to-rose-700 hover:from-rose-700 hover:to-rose-800 text-white'
                }`}
              >
                {submitting ? (
                  <>
                    <Clock className="w-5 h-5 animate-spin" />
                    Mengirim...
                  </>
                ) : (
                  <>
                    <Send className="w-5 h-5" />
                    Kirim Laporan
                  </>
                )}
              </button>
            </form>
          )}
        </div>

        {/* Recent Verified Reports */}
        <div className="bg-gradient-to-br from-gray-900 to-gray-800 rounded-2xl border border-gray-700 p-6">
          <h3 className="text-xl font-bold text-white mb-6 flex items-center gap-2">
            <CheckCircle className="w-5 h-5 text-green-400" />
            Recent Verified Reports
          </h3>

          {stats?.recent_verified && stats.recent_verified.length > 0 ? (
            <div className="space-y-3">
              {stats.recent_verified.map((report, idx) => (
                <div key={idx} className="bg-gray-800/50 rounded-xl p-4 border border-gray-700 hover:border-gray-600 transition-all">
                  <div className="flex items-start justify-between mb-2">
                    <div className="flex-1">
                      <p className="text-white font-semibold mb-1">{report.url}</p>
                      <span className="px-2 py-1 bg-red-500/20 text-red-400 rounded text-xs font-semibold border border-red-500/30">
                        {report.classification}
                      </span>
                    </div>
                    <CheckCircle className="w-5 h-5 text-green-500" />
                  </div>
                  <div className="flex items-center gap-2 text-gray-400 text-xs mt-2">
                    <Clock className="w-3 h-3" />
                    Verified {formatRelativeTime(report.verified_at)}
                  </div>
                </div>
              ))}
            </div>
          ) : (
            <div className="text-center py-8">
              <FileText className="w-12 h-12 text-gray-600 mx-auto mb-3" />
              <p className="text-gray-400">No recent verified reports</p>
            </div>
          )}

          {/* Top Reporters */}
          {stats?.top_reporters && stats.top_reporters.length > 0 && (
            <div className="mt-6 pt-6 border-t border-gray-700">
              <h4 className="text-sm font-bold text-gray-400 mb-3 uppercase">Top Contributors</h4>
              <div className="space-y-2">
                {stats.top_reporters.slice(0, 5).map((reporter, idx) => (
                  <div key={idx} className="flex items-center justify-between">
                    <div className="flex items-center gap-2">
                      <div className={`w-6 h-6 rounded-full flex items-center justify-center text-xs font-bold ${
                        idx === 0 ? 'bg-yellow-500 text-white' :
                        idx === 1 ? 'bg-gray-400 text-white' :
                        idx === 2 ? 'bg-orange-600 text-white' :
                        'bg-gray-700 text-gray-300'
                      }`}>
                        {idx + 1}
                      </div>
                      <span className="text-white text-sm">{reporter.name}</span>
                    </div>
                    <span className="text-gray-400 text-sm font-semibold">{reporter.reports} reports</span>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      </div>

      {/* Call to Action */}
      <div className="bg-gradient-to-r from-rose-900/30 to-purple-900/30 rounded-2xl border border-rose-500/30 p-8 text-center">
        <h3 className="text-2xl font-bold text-white mb-2">#BERANTAS JUDOL</h3>
        <p className="text-gray-400 mb-4">
          Bersama kita bisa memberantas judi online di Indonesia. Setiap laporan sangat berarti!
        </p>
        <div className="flex items-center justify-center gap-6 text-sm">
          <div className="flex items-center gap-2 text-green-400">
            <CheckCircle className="w-4 h-4" />
            <span>Anonymous</span>
          </div>
          <div className="flex items-center gap-2 text-blue-400">
            <Clock className="w-4 h-4" />
            <span>24-48 jam verifikasi</span>
          </div>
          <div className="flex items-center gap-2 text-purple-400">
            <Users className="w-4 h-4" />
            <span>Komunitas peduli</span>
          </div>
        </div>
      </div>
    </div>
  );
};

export default NEREModule;
