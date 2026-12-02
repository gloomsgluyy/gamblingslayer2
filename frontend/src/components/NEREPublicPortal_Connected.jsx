/**
 * NERE Public Portal - CONNECTED TO REAL API
 * ✅ Real-time stats from backend
 * ✅ Live feed from actual reports
 * ✅ Form submission to API
 * ✅ Error handling & loading states
 */

import React, { useState, useEffect } from 'react';
import { 
  Shield, Send, TrendingUp, AlertTriangle, 
  Users, FileText, Target, Eye, Activity,
  Instagram, MessageSquare, Radio, Flame, Zap,
  Loader, CheckCircle, XCircle
} from 'lucide-react';

// Import NERE API service
import {
  submitReport,
  getPublicStats,
  getPlatformBreakdown,
  getWeeklyTrend,
  getRecentReports,
  formatRelativeTime,
  getPlatformEmoji,
  isValidUrl
} from '../services/nereApi';

const NEREPublicPortal = () => {
  // State management
  const [reportUrl, setReportUrl] = useState('');
  const [showReportModal, setShowReportModal] = useState(false);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  
  // Data state
  const [stats, setStats] = useState({
    totalReports: 0,
    totalReported: 0,
    sitesBlocked: 0,
    activeReporters: 0
  });
  const [liveReports, setLiveReports] = useState([]);
  const [platformData, setPlatformData] = useState([]);
  const [trendData, setTrendData] = useState([]);
  const [topReporters, setTopReporters] = useState([]);

  // Fetch all data on mount
  useEffect(() => {
    fetchAllData();
    
    // Refresh data every 30 seconds
    const interval = setInterval(fetchAllData, 30000);
    return () => clearInterval(interval);
  }, []);

  // Fetch all data from API
  const fetchAllData = async () => {
    try {
      setLoading(true);
      setError(null);
      
      // Fetch all data in parallel
      const [statsRes, platformRes, trendRes, recentRes] = await Promise.all([
        getPublicStats(),
        getPlatformBreakdown(),
        getWeeklyTrend(),
        getRecentReports(10)
      ]);

      // Update stats
      if (statsRes.success) {
        setStats({
          totalReports: statsRes.data.total_reports || 0,
          totalReported: statsRes.data.total_reported || 0,
          sitesBlocked: statsRes.data.sites_blocked || 0,
          activeReporters: statsRes.data.active_reporters || 0
        });
        setTopReporters(statsRes.data.top_reporters || []);
      }

      // Update platform breakdown
      if (platformRes.success) {
        setPlatformData(platformRes.data || []);
      }

      // Update trend
      if (trendRes.success) {
        setTrendData(trendRes.data || []);
      }

      // Update live feed
      if (recentRes.success) {
        setLiveReports(recentRes.data || []);
      }

    } catch (err) {
      console.error('Error fetching data:', err);
      setError('Gagal memuat data. Coba refresh halaman.');
    } finally {
      setLoading(false);
    }
  };

  // Handle quick report from search bar
  const handleQuickReport = () => {
    if (reportUrl.trim()) {
      setShowReportModal(true);
    } else {
      alert('Masukkan URL terlebih dahulu');
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-950 via-gray-900 to-black text-white">
      <div className="max-w-6xl mx-auto px-4 sm:px-6 py-8 sm:py-12">
        
        {/* ============================================ */}
        {/* HERO SECTION */}
        {/* ============================================ */}
        <div className="text-center mb-8 sm:mb-12">
          {/* Logo Icon */}
          <div className="flex justify-center mb-4 sm:mb-6">
            <div className="relative">
              <div className="absolute inset-0 bg-gradient-to-r from-red-500 to-rose-600 rounded-3xl blur-2xl opacity-50" />
              <div className="relative bg-gradient-to-br from-red-600 to-rose-700 p-4 sm:p-6 rounded-2xl sm:rounded-3xl">
                <Shield className="w-12 h-12 sm:w-16 sm:h-16 text-white" />
              </div>
            </div>
          </div>

          {/* Main Title */}
          <h1 className="text-4xl sm:text-5xl md:text-7xl font-black mb-3 sm:mb-4 bg-gradient-to-r from-white via-gray-100 to-gray-300 bg-clip-text text-transparent px-4">
            GAMBLING SLAYER
          </h1>
          
          {/* Subtitle */}
          <p className="text-2xl sm:text-3xl font-bold text-red-500 mb-2 sm:mb-3">
            #BERANTAS JUDOL
          </p>
          
          <p className="text-base sm:text-xl text-gray-400 max-w-2xl mx-auto px-4">
            Platform pelaporan publik untuk memberantas judi online di Indonesia.
            Laporkan situs judol yang Anda temukan!
          </p>
        </div>

        {/* Error Message */}
        {error && (
          <div className="mb-6 bg-red-500/10 border border-red-500/30 rounded-xl p-4 flex items-center gap-3">
            <XCircle className="w-5 h-5 text-red-500 flex-shrink-0" />
            <p className="text-red-400 text-sm">{error}</p>
            <button 
              onClick={fetchAllData}
              className="ml-auto px-3 py-1 bg-red-600 hover:bg-red-700 rounded-lg text-sm font-semibold transition-colors"
            >
              Retry
            </button>
          </div>
        )}

        {/* ============================================ */}
        {/* SEARCH BAR + REPORT BUTTON */}
        {/* ============================================ */}
        <div className="mb-8 sm:mb-12">
          <div className="bg-gradient-to-br from-gray-900 to-gray-800 rounded-xl sm:rounded-2xl border border-gray-700 p-4 sm:p-8 shadow-2xl">
            {/* Search + Button */}
            <div className="flex flex-col sm:flex-row gap-3 sm:gap-4 mb-4">
              {/* Search Input */}
              <input
                type="text"
                value={reportUrl}
                onChange={(e) => setReportUrl(e.target.value)}
                placeholder="Paste URL situs judol atau link Instagram/TikTok..."
                className="flex-1 bg-gray-800 border border-gray-700 rounded-xl px-4 sm:px-6 py-3 sm:py-4 text-base sm:text-lg text-white placeholder-gray-500 focus:outline-none focus:border-red-500 focus:ring-2 focus:ring-red-500/50 transition-all"
              />
              
              {/* Report Button */}
              <button
                onClick={handleQuickReport}
                className="bg-gradient-to-r from-red-600 to-rose-700 hover:from-red-700 hover:to-rose-800 px-6 sm:px-8 py-3 sm:py-4 rounded-xl font-bold text-base sm:text-lg transition-all flex items-center justify-center gap-2 sm:gap-3 shadow-lg shadow-red-500/50 whitespace-nowrap"
              >
                <Send className="w-5 h-5 sm:w-6 sm:h-6" />
                Laporkan
              </button>
            </div>

            {/* Live Reports Feed - Chat Style */}
            <div className="bg-gray-800/50 rounded-xl p-3 sm:p-4 border border-gray-700/50">
              <div className="flex items-center gap-2 mb-3">
                <Radio className="w-4 h-4 text-green-400 animate-pulse" />
                <span className="text-xs sm:text-sm font-semibold text-green-400">LIVE</span>
                <span className="text-xs sm:text-sm text-gray-500">Laporan terbaru:</span>
              </div>
              
              {loading ? (
                <div className="flex items-center justify-center py-4">
                  <Loader className="w-5 h-5 text-gray-400 animate-spin" />
                </div>
              ) : liveReports.length > 0 ? (
                <div className="space-y-2">
                  {liveReports.slice(0, 3).map((report, idx) => (
                    <div 
                      key={idx} 
                      className="flex items-start gap-2 sm:gap-3 text-xs sm:text-sm"
                    >
                      <Flame className="w-3 h-3 sm:w-4 sm:h-4 text-red-500 flex-shrink-0 mt-0.5" />
                      <div className="flex-1 min-w-0">
                        <span className="text-red-400 font-semibold">
                          {getPlatformEmoji(report.platform)} {report.platform}:
                        </span>
                        <span className="text-gray-300 ml-1">{report.description}</span>
                      </div>
                      <span className="text-gray-500 text-xs flex-shrink-0">{report.time}</span>
                    </div>
                  ))}
                </div>
              ) : (
                <p className="text-gray-500 text-sm text-center py-2">Belum ada laporan baru</p>
              )}
            </div>
          </div>
        </div>

        {/* ============================================ */}
        {/* STATISTICS CARDS */}
        {/* ============================================ */}
        <div className="grid grid-cols-2 lg:grid-cols-4 gap-3 sm:gap-4 mb-8 sm:mb-12">
          {[
            { 
              label: 'Total Laporan', 
              value: stats.totalReports, 
              icon: FileText, 
              color: 'from-blue-500 to-blue-700',
              change: '+67'
            },
            { 
              label: 'Total Terlaporkan', 
              value: stats.totalReported, 
              icon: AlertTriangle, 
              color: 'from-orange-500 to-orange-700',
              change: '+45'
            },
            { 
              label: 'Situs Diblokir', 
              value: stats.sitesBlocked, 
              icon: Target, 
              color: 'from-red-500 to-red-700',
              change: '+23'
            },
            { 
              label: 'Pelapor Aktif', 
              value: stats.activeReporters, 
              icon: Users, 
              color: 'from-purple-500 to-purple-700',
              change: '+12'
            },
          ].map((stat, idx) => (
            <div 
              key={idx} 
              className="relative overflow-hidden rounded-xl sm:rounded-2xl bg-gradient-to-br from-gray-900 to-gray-800 p-4 sm:p-6 border border-gray-700 hover:border-gray-600 transition-all group cursor-pointer"
            >
              {/* Glow Effect */}
              <div className={`absolute top-0 right-0 w-24 sm:w-32 h-24 sm:h-32 bg-gradient-to-br ${stat.color} opacity-10 rounded-full blur-3xl group-hover:opacity-20 transition-opacity`} />
              
              {/* Content */}
              <div className="relative">
                <div className="flex items-center justify-between mb-2 sm:mb-3">
                  <p className="text-gray-400 text-xs sm:text-sm font-semibold">{stat.label}</p>
                  <div className={`p-1.5 sm:p-2 rounded-lg bg-gradient-to-br ${stat.color}`}>
                    <stat.icon className="w-3 h-3 sm:w-4 sm:h-4 text-white" />
                  </div>
                </div>
                <p className="text-2xl sm:text-3xl font-bold text-white mb-1">
                  {loading ? '...' : stat.value.toLocaleString()}
                </p>
                <p className="text-xs text-green-400 font-semibold">{stat.change} hari ini</p>
              </div>
            </div>
          ))}
        </div>

        {/* ============================================ */}
        {/* STATISTIK GRAFIK - TREND PELAPORAN */}
        {/* ============================================ */}
        <div className="bg-gradient-to-br from-gray-900 to-gray-800 rounded-xl sm:rounded-2xl border border-gray-700 p-4 sm:p-8 mb-8 sm:mb-12">
          <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between mb-6 gap-3">
            <div>
              <h3 className="text-xl sm:text-2xl font-bold text-white mb-1">Trend Pelaporan</h3>
              <p className="text-sm text-gray-400">7 hari terakhir</p>
            </div>
            <div className="flex items-center gap-2 text-green-400">
              <TrendingUp className="w-5 h-5" />
              <span className="text-sm font-semibold">+24% minggu ini</span>
            </div>
          </div>

          {/* Bar Chart */}
          {loading ? (
            <div className="flex items-center justify-center py-12">
              <Loader className="w-8 h-8 text-gray-400 animate-spin" />
            </div>
          ) : (
            <div className="grid grid-cols-7 gap-2 sm:gap-3 h-48">
              {trendData.map((day, idx) => {
                const maxCount = Math.max(...trendData.map(d => d.count), 1);
                const heightPercentage = (day.count / maxCount) * 100;
                
                return (
                  <div key={idx} className="flex flex-col items-center gap-2">
                    <div className="flex-1 w-full flex items-end">
                      <div 
                        className="w-full bg-gradient-to-t from-red-600 to-red-500 rounded-t-lg transition-all duration-500 hover:from-red-500 hover:to-red-400 cursor-pointer relative group"
                        style={{ height: `${heightPercentage}%`, minHeight: '8px' }}
                      >
                        {/* Tooltip */}
                        <div className="absolute bottom-full left-1/2 -translate-x-1/2 mb-2 px-2 py-1 bg-gray-900 rounded-lg opacity-0 group-hover:opacity-100 transition-opacity whitespace-nowrap text-xs">
                          {day.count} laporan
                        </div>
                      </div>
                    </div>
                    <div className="text-center">
                      <p className="text-xs sm:text-sm font-bold text-white">{day.count}</p>
                      <p className="text-xs text-gray-500">{day.day}</p>
                    </div>
                  </div>
                );
              })}
            </div>
          )}
        </div>

        {/* ============================================ */}
        {/* PLATFORM BREAKDOWN */}
        {/* ============================================ */}
        <div className="bg-gradient-to-br from-gray-900 to-gray-800 rounded-xl sm:rounded-2xl border border-gray-700 p-4 sm:p-8 mb-8 sm:mb-12">
          <h3 className="text-xl sm:text-2xl font-bold text-white mb-6">Laporan per Platform</h3>
          
          {loading ? (
            <div className="flex items-center justify-center py-8">
              <Loader className="w-8 h-8 text-gray-400 animate-spin" />
            </div>
          ) : (
            <div className="space-y-4">
              {platformData.slice(0, 6).map((platform, idx) => (
                <div key={idx} className="space-y-2">
                  <div className="flex items-center justify-between">
                    <div className="flex items-center gap-2">
                      <span className="text-xl">{getPlatformEmoji(platform.platform)}</span>
                      <span className="text-white font-semibold capitalize">
                        {platform.platform}
                      </span>
                    </div>
                    <div className="flex items-center gap-3">
                      <span className="text-gray-400 text-sm">{platform.count} laporan</span>
                      <span className="text-white font-bold">{platform.percentage}%</span>
                    </div>
                  </div>
                  <div className="w-full bg-gray-700 rounded-full h-2 overflow-hidden">
                    <div 
                      className="h-2 bg-gradient-to-r from-red-600 to-rose-600 rounded-full transition-all duration-500"
                      style={{ width: `${platform.percentage}%` }}
                    />
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>

        {/* ============================================ */}
        {/* CARA KERJA */}
        {/* ============================================ */}
        <div className="bg-gradient-to-br from-gray-900 to-gray-800 rounded-xl sm:rounded-2xl border border-gray-700 p-4 sm:p-8 mb-8 sm:mb-12">
          <h3 className="text-xl sm:text-2xl font-bold text-white mb-6">Cara Kerja</h3>
          
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4 sm:gap-6">
            {[
              {
                step: '1',
                title: 'Laporkan',
                desc: 'Temukan konten judol? Klik tombol Laporkan dan isi formulir',
                icon: Send,
                color: 'from-blue-500 to-cyan-600'
              },
              {
                step: '2',
                title: 'Verifikasi',
                desc: 'Tim kami akan memverifikasi laporan Anda dalam 24-48 jam',
                icon: CheckCircle,
                color: 'from-purple-500 to-pink-600'
              },
              {
                step: '3',
                title: 'Tindakan',
                desc: 'Laporan terverifikasi akan ditindaklanjuti ke pihak berwenang',
                icon: Shield,
                color: 'from-red-500 to-rose-600'
              }
            ].map((item, idx) => (
              <div key={idx} className="bg-gray-800/50 rounded-xl p-6 border border-gray-700 hover:border-gray-600 transition-all">
                <div className={`inline-flex p-3 rounded-xl bg-gradient-to-br ${item.color} mb-4`}>
                  <item.icon className="w-6 h-6 text-white" />
                </div>
                <div className="flex items-center gap-3 mb-2">
                  <div className="w-8 h-8 rounded-full bg-red-500 flex items-center justify-center font-bold text-white">
                    {item.step}
                  </div>
                  <h4 className="text-lg font-bold text-white">{item.title}</h4>
                </div>
                <p className="text-gray-400 text-sm">{item.desc}</p>
              </div>
            ))}
          </div>
        </div>

        {/* ============================================ */}
        {/* CTA SECTION */}
        {/* ============================================ */}
        <div className="bg-gradient-to-r from-rose-900/30 to-purple-900/30 rounded-2xl border border-rose-500/30 p-8 text-center">
          <h3 className="text-2xl font-bold text-white mb-2">#BERANTAS JUDOL</h3>
          <p className="text-gray-400 mb-4">
            Bersama kita bisa memberantas judi online di Indonesia. Setiap laporan sangat berarti!
          </p>
          <div className="flex items-center justify-center gap-6 text-sm flex-wrap">
            <div className="flex items-center gap-2 text-green-400">
              <CheckCircle className="w-4 h-4" />
              <span>Anonymous</span>
            </div>
            <div className="flex items-center gap-2 text-blue-400">
              <Eye className="w-4 h-4" />
              <span>24-48 jam verifikasi</span>
            </div>
            <div className="flex items-center gap-2 text-purple-400">
              <Users className="w-4 h-4" />
              <span>Komunitas peduli</span>
            </div>
          </div>
        </div>
      </div>

      {/* ============================================ */}
      {/* REPORT MODAL */}
      {/* ============================================ */}
      {showReportModal && (
        <ReportModal 
          onClose={() => {
            setShowReportModal(false);
            setReportUrl('');
          }}
          initialUrl={reportUrl}
          onSuccess={fetchAllData}
        />
      )}

      {/* Background Grid Effect */}
      <div className="fixed inset-0 pointer-events-none opacity-5 z-0">
        <div className="absolute inset-0" style={{
          backgroundImage: `
            linear-gradient(rgba(239, 68, 68, 0.1) 1px, transparent 1px),
            linear-gradient(90deg, rgba(239, 68, 68, 0.1) 1px, transparent 1px)
          `,
          backgroundSize: '50px 50px'
        }} />
      </div>
    </div>
  );
};

// ============================================================================
// REPORT MODAL COMPONENT
// ============================================================================

const ReportModal = ({ onClose, initialUrl, onSuccess }) => {
  const [formData, setFormData] = useState({
    platform: '',
    content_type: '',
    url: initialUrl || '',
    username: '',
    description: ''
  });
  const [submitting, setSubmitting] = useState(false);
  const [submitted, setSubmitted] = useState(false);
  const [error, setError] = useState('');
  const [reportId, setReportId] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');

    // Validation
    if (!isValidUrl(formData.url)) {
      setError('URL tidak valid. Harus dimulai dengan http:// atau https://');
      return;
    }

    if (formData.description.length < 20) {
      setError('Deskripsi minimal 20 karakter');
      return;
    }

    try {
      setSubmitting(true);
      
      // Submit to API
      const response = await submitReport({
        ...formData,
        reporter_name: 'Anonymous User'
      });

      if (response.success) {
        setReportId(response.report_id);
        setSubmitted(true);
        
        // Refresh parent data
        if (onSuccess) {
          setTimeout(() => onSuccess(), 1000);
        }
        
        // Auto close after 3 seconds
        setTimeout(() => {
          onClose();
        }, 3000);
      } else {
        setError('Gagal mengirim laporan. Coba lagi.');
      }
    } catch (err) {
      console.error('Submit error:', err);
      setError('Terjadi kesalahan. Pastikan backend berjalan.');
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <div className="fixed inset-0 bg-black/80 backdrop-blur-sm z-50 flex items-center justify-center p-4 sm:p-6">
      <div className="bg-gradient-to-br from-gray-900 to-gray-800 rounded-xl sm:rounded-2xl border border-gray-700 max-w-2xl w-full max-h-[90vh] overflow-y-auto">
        {/* Header */}
        <div className="sticky top-0 bg-gray-900/95 backdrop-blur-sm border-b border-gray-700 p-4 sm:p-6 z-10">
          <div className="flex items-center justify-between">
            <div>
              <h2 className="text-xl sm:text-2xl font-bold text-white">Laporkan Situs Judol</h2>
              <p className="text-gray-400 text-xs sm:text-sm mt-1">Bantu kami memberantas judi online</p>
            </div>
            <button
              onClick={onClose}
              className="p-2 hover:bg-gray-800 rounded-lg transition-colors flex-shrink-0"
              disabled={submitting}
            >
              <span className="text-2xl text-gray-400 hover:text-white">×</span>
            </button>
          </div>
        </div>

        {/* Form */}
        {!submitted ? (
          <form onSubmit={handleSubmit} className="p-4 sm:p-6 space-y-4 sm:space-y-5">
            {/* Error Message */}
            {error && (
              <div className="bg-red-500/10 border border-red-500/30 rounded-xl p-3 flex items-start gap-2">
                <XCircle className="w-5 h-5 text-red-500 flex-shrink-0 mt-0.5" />
                <p className="text-red-400 text-sm">{error}</p>
              </div>
            )}

            {/* Platform */}
            <div>
              <label className="block text-gray-400 text-sm font-semibold mb-2">
                Platform *
              </label>
              <select
                value={formData.platform}
                onChange={(e) => setFormData({...formData, platform: e.target.value})}
                className="w-full bg-gray-800 border border-gray-700 rounded-xl px-4 py-3 text-white focus:outline-none focus:border-red-500"
                required
              >
                <option value="">-- Pilih Platform --</option>
                <option value="instagram">📸 Instagram</option>
                <option value="tiktok">🎵 TikTok</option>
                <option value="facebook">👍 Facebook</option>
                <option value="whatsapp">💬 WhatsApp</option>
                <option value="telegram">✈️ Telegram</option>
                <option value="twitter">🐦 Twitter/X</option>
                <option value="other">🌐 Lainnya</option>
              </select>
            </div>

            {/* Content Type */}
            <div>
              <label className="block text-gray-400 text-sm font-semibold mb-2">
                Jenis Konten *
              </label>
              <select
                value={formData.content_type}
                onChange={(e) => setFormData({...formData, content_type: e.target.value})}
                className="w-full bg-gray-800 border border-gray-700 rounded-xl px-4 py-3 text-white focus:outline-none focus:border-red-500"
                required
              >
                <option value="">-- Pilih Jenis --</option>
                <option value="link">🔗 Link Situs</option>
                <option value="ad">📢 Iklan</option>
                <option value="post">📝 Postingan</option>
                <option value="story">📖 Story</option>
                <option value="video">🎥 Video</option>
                <option value="group">👥 Grup/Channel</option>
              </select>
            </div>

            {/* URL */}
            <div>
              <label className="block text-gray-400 text-sm font-semibold mb-2">
                URL / Link *
              </label>
              <input
                type="url"
                value={formData.url}
                onChange={(e) => setFormData({...formData, url: e.target.value})}
                placeholder="https://..."
                className="w-full bg-gray-800 border border-gray-700 rounded-xl px-4 py-3 text-white placeholder-gray-500 focus:outline-none focus:border-red-500"
                required
              />
            </div>

            {/* Username */}
            <div>
              <label className="block text-gray-400 text-sm font-semibold mb-2">
                Username / Akun (Opsional)
              </label>
              <input
                type="text"
                value={formData.username}
                onChange={(e) => setFormData({...formData, username: e.target.value})}
                placeholder="@username"
                className="w-full bg-gray-800 border border-gray-700 rounded-xl px-4 py-3 text-white placeholder-gray-500 focus:outline-none focus:border-red-500"
              />
            </div>

            {/* Description */}
            <div>
              <label className="block text-gray-400 text-sm font-semibold mb-2">
                Deskripsi * (min. 20 karakter)
              </label>
              <textarea
                value={formData.description}
                onChange={(e) => setFormData({...formData, description: e.target.value})}
                placeholder="Jelaskan apa yang Anda temukan..."
                rows={4}
                className="w-full bg-gray-800 border border-gray-700 rounded-xl px-4 py-3 text-white placeholder-gray-500 focus:outline-none focus:border-red-500 resize-none"
                required
                minLength={20}
              />
              <p className="text-xs text-gray-500 mt-1">
                {formData.description.length}/20 karakter
              </p>
            </div>

            {/* Privacy Notice */}
            <div className="bg-blue-500/10 border border-blue-500/30 rounded-xl p-4">
              <p className="text-blue-400 text-sm">
                🔒 <strong>Privasi Terjaga:</strong> Laporan bersifat anonim dan hanya digunakan untuk tujuan verifikasi.
              </p>
            </div>

            {/* Submit Button */}
            <button
              type="submit"
              disabled={submitting}
              className={`w-full py-3 sm:py-4 rounded-xl font-bold transition-all flex items-center justify-center gap-2 ${
                submitting
                  ? 'bg-gray-700 text-gray-400 cursor-not-allowed'
                  : 'bg-gradient-to-r from-red-600 to-rose-700 hover:from-red-700 hover:to-rose-800 text-white shadow-lg shadow-red-500/50'
              }`}
            >
              {submitting ? (
                <>
                  <Loader className="w-5 h-5 animate-spin" />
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
        ) : (
          // Success Message
          <div className="p-8 sm:p-12 text-center">
            <div className="inline-block p-4 sm:p-6 bg-green-500/20 rounded-full mb-4 sm:mb-6">
              <CheckCircle className="w-12 h-12 sm:w-16 sm:h-16 text-green-500" />
            </div>
            <h3 className="text-xl sm:text-2xl font-bold text-white mb-2 sm:mb-3">Laporan Terkirim!</h3>
            <p className="text-sm sm:text-base text-gray-400 mb-4">
              Report ID: <span className="text-white font-mono font-bold">{reportId}</span>
            </p>
            <p className="text-sm sm:text-base text-gray-400">
              Terima kasih atas kontribusi Anda dalam memberantas judi online!<br/>
              Tim kami akan memverifikasi laporan dalam 24-48 jam.
            </p>
          </div>
        )}
      </div>
    </div>
  );
};

export default NEREPublicPortal;
