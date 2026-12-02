/**
 * GESE Module - Gambling Ecosystem Search Engine
 * 🔧 FIXED VERSION - All UI bugs resolved
 * 
 * FIXES:
 * ✅ Classification badges no longer cut off
 * ✅ Stats remain global (don't change with filters)
 * ✅ "Check Manually" button added to modal
 * ✅ Progress bar without percentage (uses keyword count)
 * ✅ Suspected sites now tracked properly
 */

import React, { useState, useEffect, useRef } from 'react';
import { 
  Globe, Search, Play, Pause, RefreshCw, Download, 
  Eye, AlertTriangle, CheckCircle, XCircle, Clock,
  TrendingUp, Network, Shield, Activity, Loader, ExternalLink
} from 'lucide-react';
import {
  triggerGeseScan,
  getScanStatus,
  getDetections,
  getDetectionDetails,
  getStats,
  formatClassification,
  getClassificationColor,
  formatRelativeTime,
  formatConfidence
} from '../../frontend/src/services/api';

const GESEModule = () => {
  // State management
  const [searchQuery, setSearchQuery] = useState('');
  const [isScanning, setIsScanning] = useState(false);
  const [currentScan, setCurrentScan] = useState(null);
  const [allDetections, setAllDetections] = useState([]); // All detections (unfiltered)
  const [filteredDetections, setFilteredDetections] = useState([]); // Filtered detections
  const [selectedDetection, setSelectedDetection] = useState(null);
  const [loading, setLoading] = useState(false);
  const [filter, setFilter] = useState('all');
  
  // 🔧 FIX: Global stats that don't change with filters
  const [globalStats, setGlobalStats] = useState({
    total: 0,
    direct_judol: 0,
    deface_forward: 0,
    suspected: 0
  });

  // Use ref for polling interval to persist across renders
  const pollingIntervalRef = useRef(null);

  // Fetch initial data
  useEffect(() => {
    fetchAllData();
  }, []);

  // Apply filter when changed
  useEffect(() => {
    applyFilter();
  }, [filter, allDetections]);

  // Cleanup on unmount
  useEffect(() => {
    return () => {
      if (pollingIntervalRef.current) {
        clearInterval(pollingIntervalRef.current);
      }
    };
  }, []);

  // 🔧 FIX: Fetch all data and update global stats
  const fetchAllData = async () => {
    try {
      setLoading(true);
      
      // Fetch all detections (no filter)
      const detectionsResponse = await getDetections({ limit: 100 });
      const allDets = detectionsResponse.data.detections || [];
      setAllDetections(allDets);
      
      // Fetch global stats from API
      try {
        const statsResponse = await getStats();
        setGlobalStats({
          total: statsResponse.data.total_sites_scanned || 0,
          direct_judol: statsResponse.data.direct_judol || 0,
          deface_forward: statsResponse.data.deface_forward || 0,
          suspected: statsResponse.data.suspected || 0
        });
      } catch (error) {
        // Fallback: calculate from detections
        setGlobalStats({
          total: allDets.length,
          direct_judol: allDets.filter(d => d.classification === 'DIRECT_JUDOL').length,
          deface_forward: allDets.filter(d => d.classification === 'DEFACE_FORWARD').length,
          suspected: allDets.filter(d => d.classification === 'SUSPECTED').length
        });
      }
      
    } catch (error) {
      console.error('Error fetching data:', error);
    } finally {
      setLoading(false);
    }
  };

  // 🔧 FIX: Apply filter without changing global stats
  const applyFilter = () => {
    if (filter === 'all') {
      setFilteredDetections(allDetections);
    } else {
      setFilteredDetections(
        allDetections.filter(d => d.classification === filter)
      );
    }
  };

  // Start polling for scan status
  const startPolling = (scanId) => {
    let pollCount = 0;
    const maxPolls = 200; // Max 10 minutes at 3s interval
    
    console.log(`🔄 Starting polling for scan: ${scanId}`);
    
    // Clear any existing interval
    if (pollingIntervalRef.current) {
      clearInterval(pollingIntervalRef.current);
    }
    
    pollingIntervalRef.current = setInterval(async () => {
      try {
        pollCount++;
        
        // Get scan status
        const response = await getScanStatus(scanId);
        const statusData = response.data;
        
        console.log(`📊 Poll #${pollCount}:`, {
          status: statusData.status,
          keywords_done: statusData.progress?.keywords_completed || 0,
          keywords_total: statusData.progress?.keywords_total || 0,
          current_step: statusData.progress?.current_step || ''
        });
        
        // Update scan state
        setCurrentScan(statusData);
        
        // Check if completed or failed
        if (statusData.status === 'completed') {
          console.log('✅ Scan completed successfully!');
          clearInterval(pollingIntervalRef.current);
          pollingIntervalRef.current = null;
          setIsScanning(false);
          
          // Refresh all data to show new results
          setTimeout(() => {
            fetchAllData();
          }, 1000);
          
        } else if (statusData.status === 'failed') {
          console.error('❌ Scan failed:', statusData.error);
          clearInterval(pollingIntervalRef.current);
          pollingIntervalRef.current = null;
          setIsScanning(false);
          alert(`Scan failed: ${statusData.error || 'Unknown error'}`);
        }
        
        // Stop if max polls reached
        if (pollCount >= maxPolls) {
          console.warn('⚠️ Polling timeout - scan took too long');
          clearInterval(pollingIntervalRef.current);
          pollingIntervalRef.current = null;
          setIsScanning(false);
          alert('Scan is taking longer than expected. It may still be running in the background.');
        }
        
      } catch (error) {
        console.error('❌ Polling error:', error);
        
        // Stop polling after 3 consecutive errors
        if (pollCount >= 3) {
          clearInterval(pollingIntervalRef.current);
          pollingIntervalRef.current = null;
          setIsScanning(false);
          alert('Lost connection to backend. Please check if server is running.');
        }
      }
    }, 3000); // Poll every 3 seconds
  };

  // Trigger manual scan
  const handleScan = async () => {
    if (!searchQuery.trim()) {
      alert('Please enter keywords to scan');
      return;
    }

    try {
      setIsScanning(true);
      
      const keywords = searchQuery.split(',').map(k => k.trim()).filter(k => k);
      
      console.log('🚀 Triggering scan with keywords:', keywords);
      
      const response = await triggerGeseScan({
        keywords: keywords,
        max_results: 10,
        headless: true
      });

      const scanId = response.data.scan_id;
      console.log('✅ Scan started:', scanId);
      
      // Initialize scan state
      setCurrentScan({
        scan_id: scanId,
        status: 'queued',
        keywords: keywords,
        progress: { 
          keywords_completed: 0,
          keywords_total: keywords.length,
          current_keyword: keywords[0] || '',
          current_step: 'Initializing scan...'
        }
      });

      // Start polling immediately
      startPolling(scanId);

    } catch (error) {
      console.error('❌ Error triggering scan:', error);
      setIsScanning(false);
      alert('Failed to start scan: ' + (error.response?.data?.detail || error.message));
    }
  };

  // Stop scan
  const handleStopScan = () => {
    if (pollingIntervalRef.current) {
      clearInterval(pollingIntervalRef.current);
      pollingIntervalRef.current = null;
    }
    setIsScanning(false);
    setCurrentScan(null);
  };

  // View detection details
  const viewDetails = async (detectionId) => {
    try {
      const response = await getDetectionDetails(detectionId);
      setSelectedDetection(response.data);
    } catch (error) {
      console.error('Error fetching details:', error);
    }
  };

  // 🔧 FIX: Open URL in new tab
  const openUrlManually = (url) => {
    window.open(url, '_blank', 'noopener,noreferrer');
  };

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="bg-gradient-to-br from-purple-900/30 to-gray-900 rounded-2xl border border-purple-500/30 p-6">
        <div className="flex items-center gap-3 mb-6">
          <div className="p-3 rounded-xl bg-purple-500">
            <Globe className="w-6 h-6 text-white" />
          </div>
          <div>
            <h2 className="text-2xl font-bold text-white">Gambling Ecosystem Search Engine</h2>
            <p className="text-gray-400">Real-time autonomous detection & infrastructure mapping</p>
          </div>
        </div>

        {/* Search Interface */}
        <div className="flex gap-3">
          <div className="flex-1 relative">
            <Search className="absolute left-4 top-1/2 -translate-y-1/2 w-5 h-5 text-gray-400" />
            <input
              type="text"
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              onKeyPress={(e) => e.key === 'Enter' && !isScanning && handleScan()}
              placeholder="Enter keywords (e.g., slot gacor, maxwin88, wd88)"
              className="w-full bg-gray-800/50 border border-gray-700 rounded-xl pl-12 pr-4 py-3 text-white placeholder-gray-500 focus:outline-none focus:border-purple-500 transition-colors"
              disabled={isScanning}
            />
          </div>
          {!isScanning ? (
            <button
              onClick={handleScan}
              disabled={isScanning}
              className="px-6 py-3 rounded-xl font-semibold transition-all flex items-center gap-2 bg-gradient-to-r from-purple-600 to-purple-700 hover:from-purple-700 hover:to-purple-800 text-white"
            >
              <Play className="w-5 h-5" />
              Start Scan
            </button>
          ) : (
            <button
              onClick={handleStopScan}
              className="px-6 py-3 rounded-xl font-semibold transition-all flex items-center gap-2 bg-red-600 hover:bg-red-700 text-white"
            >
              <Pause className="w-5 h-5" />
              Stop
            </button>
          )}
          <button
            onClick={fetchAllData}
            className="px-4 py-3 bg-gray-800 hover:bg-gray-700 rounded-xl transition-colors"
            title="Refresh"
          >
            <RefreshCw className="w-5 h-5 text-white" />
          </button>
        </div>

        {/* 🔧 FIX: Active Scan Progress - WITHOUT PERCENTAGE */}
        {currentScan && isScanning && (
          <div className="mt-4 p-4 bg-purple-500/10 border border-purple-500/30 rounded-xl">
            <div className="flex items-center justify-between mb-2">
              <div className="flex items-center gap-2">
                <Loader className="w-4 h-4 text-purple-400 animate-spin" />
                <span className="text-sm text-purple-400 font-semibold">
                  Active Scan: {currentScan.keywords?.join(', ')}
                </span>
              </div>
              <span className="text-sm text-white font-bold">
                {currentScan.progress?.keywords_completed || 0}/{currentScan.progress?.keywords_total || 0} keywords
              </span>
            </div>
            
            {/* Progress Bar - Visual only, no percentage */}
            <div className="w-full bg-gray-800 rounded-full h-2 mb-2 overflow-hidden">
              <div
                className="bg-gradient-to-r from-purple-500 to-purple-600 h-2 rounded-full transition-all duration-500"
                style={{ 
                  width: `${((currentScan.progress?.keywords_completed || 0) / (currentScan.progress?.keywords_total || 1)) * 100}%` 
                }}
              />
            </div>
            
            <div className="flex items-center justify-between text-xs text-gray-400">
              <span>
                Status: {currentScan.status}
              </span>
              {currentScan.progress?.current_step && (
                <span className="text-purple-400">{currentScan.progress.current_step}</span>
              )}
            </div>
          </div>
        )}
      </div>

      {/* 🔧 FIX: Stats Cards - GLOBAL, NOT FILTERED */}
      <div className="grid grid-cols-4 gap-4">
        {[
          { label: 'Total Detected', value: globalStats.total, icon: Activity, color: 'from-blue-500 to-blue-700' },
          { label: 'Direct Judol', value: globalStats.direct_judol, icon: AlertTriangle, color: 'from-red-500 to-red-700' },
          { label: 'Deface Forward', value: globalStats.deface_forward, icon: Shield, color: 'from-orange-500 to-orange-700' },
          { label: 'Suspected', value: globalStats.suspected, icon: Eye, color: 'from-yellow-500 to-yellow-700' },
        ].map((stat, idx) => (
          <div key={idx} className="bg-gradient-to-br from-gray-900 to-gray-800 rounded-xl border border-gray-700 p-4 hover:border-gray-600 transition-all">
            <div className="flex items-center justify-between mb-2">
              <p className="text-gray-400 text-xs">{stat.label}</p>
              <div className={`p-2 rounded-lg bg-gradient-to-br ${stat.color}`}>
                <stat.icon className="w-4 h-4 text-white" />
              </div>
            </div>
            <p className="text-3xl font-bold text-white">{stat.value}</p>
          </div>
        ))}
      </div>

      {/* Filters */}
      <div className="flex gap-2">
        {[
          { id: 'all', label: 'All Detections' },
          { id: 'DIRECT_JUDOL', label: 'Direct Judol' },
          { id: 'DEFACE_FORWARD', label: 'Deface Forward' },
          { id: 'SUSPECTED', label: 'Suspected' },
        ].map((f) => (
          <button
            key={f.id}
            onClick={() => setFilter(f.id)}
            className={`px-4 py-2 rounded-lg font-semibold text-sm transition-all ${
              filter === f.id
                ? 'bg-purple-600 text-white'
                : 'bg-gray-800 text-gray-400 hover:bg-gray-700 hover:text-white'
            }`}
          >
            {f.label}
          </button>
        ))}
      </div>

      {/* Recent Discoveries Table */}
      <div className="bg-gradient-to-br from-gray-900 to-gray-800 rounded-2xl border border-gray-700 overflow-hidden">
        <div className="p-6 border-b border-gray-700">
          <h3 className="text-xl font-bold text-white flex items-center gap-2">
            <Network className="w-5 h-5 text-purple-400" />
            Recent Discoveries
            {filter !== 'all' && (
              <span className="text-sm text-gray-400 font-normal">
                (Filtered: {filteredDetections.length} results)
              </span>
            )}
          </h3>
        </div>

        {loading ? (
          <div className="p-12 text-center">
            <Loader className="w-8 h-8 text-purple-500 animate-spin mx-auto mb-4" />
            <p className="text-gray-400">Loading detections...</p>
          </div>
        ) : filteredDetections.length === 0 ? (
          <div className="p-12 text-center">
            <AlertTriangle className="w-12 h-12 text-gray-600 mx-auto mb-4" />
            <p className="text-gray-400">No detections found</p>
            <p className="text-gray-500 text-sm mt-2">Start a scan to discover gambling sites</p>
          </div>
        ) : (
          <div className="overflow-x-auto">
            <table className="w-full">
              <thead className="bg-gray-800/50">
                <tr>
                  <th className="px-6 py-3 text-left text-xs font-semibold text-gray-400 uppercase">Domain</th>
                  <th className="px-6 py-3 text-left text-xs font-semibold text-gray-400 uppercase">Classification</th>
                  <th className="px-6 py-3 text-left text-xs font-semibold text-gray-400 uppercase">Confidence</th>
                  <th className="px-6 py-3 text-left text-xs font-semibold text-gray-400 uppercase">Detected</th>
                  <th className="px-6 py-3 text-left text-xs font-semibold text-gray-400 uppercase">Actions</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-gray-700/50">
                {filteredDetections.map((detection) => (
                  <tr key={detection.id} className="hover:bg-gray-800/30 transition-colors">
                    <td className="px-6 py-4">
                      <div>
                        <p className="text-white font-medium">{detection.title}</p>
                        <p className="text-gray-500 text-sm truncate max-w-md">{detection.url}</p>
                      </div>
                    </td>
                    <td className="px-6 py-4">
                      {/* 🔧 FIX: Badge with whitespace-nowrap to prevent line break */}
                      <span className={`inline-block px-3 py-1 rounded-full text-xs font-semibold border whitespace-nowrap ${getClassificationColor(detection.classification)}`}>
                        {formatClassification(detection.classification)}
                      </span>
                    </td>
                    <td className="px-6 py-4">
                      <span className="text-white font-bold">{formatConfidence(detection.confidence_score)}</span>
                    </td>
                    <td className="px-6 py-4">
                      <div className="flex items-center gap-2 text-gray-400 text-sm">
                        <Clock className="w-4 h-4" />
                        {formatRelativeTime(detection.detected_at)}
                      </div>
                    </td>
                    <td className="px-6 py-4">
                      <button
                        onClick={() => viewDetails(detection.id)}
                        className="px-3 py-1 bg-purple-600 hover:bg-purple-700 rounded-lg text-white text-sm font-semibold transition-colors flex items-center gap-1"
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

      {/* 🔧 FIX: Detection Details Modal with "Check Manually" Button */}
      {selectedDetection && (
        <div className="fixed inset-0 bg-black/80 backdrop-blur-sm z-50 flex items-center justify-center p-6">
          <div className="bg-gray-900 rounded-2xl border border-gray-700 max-w-3xl w-full max-h-[90vh] overflow-y-auto">
            <div className="p-6 border-b border-gray-700 flex items-center justify-between sticky top-0 bg-gray-900 z-10">
              <h3 className="text-xl font-bold text-white">Detection Details</h3>
              <button
                onClick={() => setSelectedDetection(null)}
                className="p-2 hover:bg-gray-800 rounded-lg transition-colors"
              >
                <XCircle className="w-6 h-6 text-gray-400" />
              </button>
            </div>

            <div className="p-6 space-y-6">
              {/* Title & Classification */}
              <div>
                <h4 className="text-2xl font-bold text-white mb-2">{selectedDetection.title}</h4>
                <span className={`inline-block px-3 py-1 rounded-full text-sm font-semibold border whitespace-nowrap ${getClassificationColor(selectedDetection.classification)}`}>
                  {formatClassification(selectedDetection.classification)}
                </span>
              </div>

              {/* URLs */}
              <div>
                <label className="text-gray-400 text-sm font-semibold mb-2 block">Original URL</label>
                <div className="bg-gray-800 rounded-lg p-3 break-all">
                  <p className="text-white">{selectedDetection.url}</p>
                </div>
              </div>

              {selectedDetection.real_judol_urls && selectedDetection.real_judol_urls.length > 0 && (
                <div>
                  <label className="text-gray-400 text-sm font-semibold mb-2 block">Real Judol URLs ({selectedDetection.real_judol_urls.length})</label>
                  <div className="space-y-2">
                    {selectedDetection.real_judol_urls.map((url, idx) => (
                      <div key={idx} className="bg-gray-800 rounded-lg p-3">
                        <p className="text-white break-all text-sm">{url}</p>
                      </div>
                    ))}
                  </div>
                </div>
              )}

              {/* Confidence & Metadata */}
              <div className="grid grid-cols-2 gap-4">
                <div>
                  <label className="text-gray-400 text-sm font-semibold mb-2 block">Confidence Score</label>
                  <p className="text-2xl font-bold text-white">{selectedDetection.confidence_score}%</p>
                </div>
                <div>
                  <label className="text-gray-400 text-sm font-semibold mb-2 block">Detected At</label>
                  <p className="text-white">{new Date(selectedDetection.detected_at).toLocaleString()}</p>
                </div>
              </div>

              {/* Mismatch Info */}
              {selectedDetection.mismatch_info && (
                <div>
                  <label className="text-gray-400 text-sm font-semibold mb-2 block">Mismatch Analysis</label>
                  <div className="bg-gray-800 rounded-lg p-4 space-y-2">
                    <div className="flex justify-between">
                      <span className="text-gray-400">Domain Type</span>
                      <span className="text-white font-semibold">{selectedDetection.mismatch_info.domain_type}</span>
                    </div>
                    <div className="flex justify-between">
                      <span className="text-gray-400">Content Type</span>
                      <span className="text-white font-semibold">{selectedDetection.mismatch_info.content_type}</span>
                    </div>
                    <div className="flex justify-between">
                      <span className="text-gray-400">Mismatch Detected</span>
                      <span className={`font-semibold ${selectedDetection.mismatch_info.is_mismatch ? 'text-red-500' : 'text-green-500'}`}>
                        {selectedDetection.mismatch_info.is_mismatch ? 'Yes' : 'No'}
                      </span>
                    </div>
                  </div>
                </div>
              )}

              {/* Extraction Info */}
              {selectedDetection.extraction_info && (
                <div>
                  <label className="text-gray-400 text-sm font-semibold mb-2 block">Extraction Summary</label>
                  <div className="bg-gray-800 rounded-lg p-4 space-y-2">
                    <div className="flex justify-between">
                      <span className="text-gray-400">Elements Checked</span>
                      <span className="text-white font-semibold">{selectedDetection.extraction_info.elements_checked}</span>
                    </div>
                    <div className="flex justify-between">
                      <span className="text-gray-400">Successful Extractions</span>
                      <span className="text-white font-semibold">{selectedDetection.extraction_info.successful_extractions}</span>
                    </div>
                  </div>
                </div>
              )}
            </div>

            {/* 🔧 FIX: Footer with "Check Manually" Button */}
            <div className="p-6 border-t border-gray-700 bg-gray-800/50">
              <div className="grid grid-cols-2 gap-3">
                <button
                  onClick={() => openUrlManually(selectedDetection.url)}
                  className="bg-blue-600 hover:bg-blue-700 text-white font-semibold py-3 rounded-xl transition-colors flex items-center justify-center gap-2"
                >
                  <ExternalLink className="w-5 h-5" />
                  Check Manually
                </button>
                <button
                  onClick={() => setSelectedDetection(null)}
                  className="bg-gray-700 hover:bg-gray-600 text-white font-semibold py-3 rounded-xl transition-colors"
                >
                  Close
                </button>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default GESEModule;
