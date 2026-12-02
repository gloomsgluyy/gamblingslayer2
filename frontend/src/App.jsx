/**
 * Main App Component - Gambling Slayer
 * ✅ GESE Module integrated
 * ✅ NERE Admin Module integrated
 */

import React, { useState } from 'react';
import { 
  Shield, Globe, Users, FileText, Radio, 
  Activity, Layers, Server, TrendingUp 
} from 'lucide-react';
import GESEModule from './components/GESEModule';
import NEREModule from './components/NEREModule'; // Existing admin view (if you have it)
import NEREAdminModule from './components/NEREAdminModule'; // NEW: Full admin module

function App() {
  const [activeModule, setActiveModule] = useState('gese');

  const modules = [
    { 
      id: 'overview', 
      name: 'Overview', 
      icon: Layers, 
      color: 'bg-blue-500',
      subtitle: 'Dashboard',
      component: null // Coming soon
    },
    { 
      id: 'gese', 
      name: 'GESE', 
      icon: Globe, 
      color: 'bg-purple-500',
      subtitle: 'Ecosystem Search',
      component: GESEModule
    },
    { 
      id: 'nere', 
      name: 'NERE', 
      icon: Users, 
      color: 'bg-rose-500',
      subtitle: 'Public Reports',
      component: NEREAdminModule // ✅ Use new admin module
    },
    // Future modules - show as "Coming Soon"
    { 
      id: 'cme', 
      name: 'CME', 
      icon: Activity, 
      color: 'bg-yellow-500', 
      subtitle: 'Counter Mobility',
      component: null
    },
    { 
      id: 'sir', 
      name: 'SIR', 
      icon: Server, 
      color: 'bg-cyan-500', 
      subtitle: 'Shadow Infrastructure',
      component: null
    },
  ];

  const activeModuleData = modules.find(m => m.id === activeModule);
  const ActiveComponent = activeModuleData?.component;

  return (
    <div className="min-h-screen bg-gray-950 text-white">
      {/* Header */}
      <header className="border-b border-gray-800 bg-gray-900/50 backdrop-blur-sm sticky top-0 z-40">
        <div className="max-w-7xl mx-auto px-6 py-4">
          <div className="flex items-center justify-between">
            {/* Logo */}
            <div className="flex items-center gap-4">
              <div className="relative">
                <div className="absolute inset-0 bg-gradient-to-r from-red-500 to-purple-600 rounded-2xl blur-xl opacity-50" />
                <div className="relative bg-gradient-to-br from-red-600 to-purple-700 p-3 rounded-2xl">
                  <Shield className="w-8 h-8 text-white" />
                </div>
              </div>
              <div>
                <h1 className="text-3xl font-bold bg-gradient-to-r from-white via-gray-200 to-gray-400 bg-clip-text text-transparent">
                  GAMBLING SLAYER
                </h1>
                <p className="text-gray-400 text-sm">Threat Intelligence Platform</p>
              </div>
            </div>

            {/* Status Indicator */}
            <div className="flex items-center gap-4">
              <div className="flex items-center gap-2 bg-gray-800/50 backdrop-blur-sm border border-gray-700 px-4 py-2 rounded-xl">
                <div className="w-2 h-2 bg-green-500 rounded-full animate-pulse" />
                <span className="text-sm text-gray-300">All Systems Operational</span>
              </div>
              <button className="bg-gradient-to-r from-red-600 to-red-700 hover:from-red-700 hover:to-red-800 px-6 py-2 rounded-xl text-white font-semibold transition-all flex items-center gap-2 border border-red-500/50">
                <FileText className="w-4 h-4" />
                Export Report
              </button>
            </div>
          </div>
        </div>
      </header>

      {/* Main Container */}
      <div className="max-w-7xl mx-auto px-6 py-6">
        <div className="flex gap-6">
          {/* Sidebar Navigation */}
          <div className="w-72 space-y-2">
            <div className="bg-gray-900/50 backdrop-blur-sm rounded-2xl border border-gray-800 p-3">
              {modules.map((module) => (
                <button
                  key={module.id}
                  onClick={() => setActiveModule(module.id)}
                  className={`w-full flex items-center gap-3 px-4 py-3 rounded-xl transition-all mb-2 ${
                    activeModule === module.id
                      ? `${module.color} text-white shadow-lg`
                      : 'text-gray-400 hover:bg-gray-800 hover:text-white'
                  }`}
                >
                  <module.icon className="w-5 h-5" />
                  <div className="flex-1 text-left">
                    <p className="font-bold text-sm">{module.name}</p>
                    {module.subtitle && (
                      <p className={`text-xs ${activeModule === module.id ? 'text-white/80' : 'text-gray-500'}`}>
                        {module.subtitle}
                      </p>
                    )}
                  </div>
                </button>
              ))}
            </div>

            {/* Quick Stats Panel */}
            <div className="bg-gray-900/50 backdrop-blur-sm rounded-2xl border border-gray-800 p-4">
              <h3 className="text-white font-bold mb-3 text-sm">Quick Stats</h3>
              <div className="space-y-2">
                {[
                  { label: 'Detection Rate', value: '94%', color: 'bg-green-500' },
                  { label: 'Active Scans', value: '3', color: 'bg-blue-500' },
                  { label: 'Reports Today', value: '67', color: 'bg-yellow-500' },
                ].map((stat, idx) => (
                  <div key={idx}>
                    <div className="flex justify-between mb-1">
                      <span className="text-xs text-gray-400">{stat.label}</span>
                      <span className="text-xs text-white font-bold">{stat.value}</span>
                    </div>
                    <div className="w-full bg-gray-800 rounded-full h-1.5">
                      <div 
                        className={`${stat.color} h-1.5 rounded-full transition-all duration-500`} 
                        style={{ width: stat.value }}
                      />
                    </div>
                  </div>
                ))}
              </div>
            </div>

            {/* Info Card */}
            <div className="bg-gradient-to-br from-purple-900/30 to-gray-900 rounded-2xl border border-purple-500/30 p-4">
              <h4 className="text-white font-bold text-sm mb-2">💡 About This Platform</h4>
              <p className="text-gray-400 text-xs leading-relaxed">
                Autonomous threat intelligence platform untuk mendeteksi dan memberantas judi online di Indonesia.
              </p>
            </div>
          </div>

          {/* Main Content Area */}
          <div className="flex-1">
            {ActiveComponent ? (
              <ActiveComponent />
            ) : (
              <div className="bg-gradient-to-br from-gray-900 to-gray-800 rounded-2xl border border-gray-700 p-12 text-center">
                <div className="inline-block p-4 bg-gray-800 rounded-2xl mb-4">
                  {activeModuleData?.icon && (
                    <activeModuleData.icon className="w-12 h-12 text-gray-400" />
                  )}
                </div>
                <h3 className="text-2xl font-bold text-white mb-2">
                  {activeModuleData?.name}
                </h3>
                <p className="text-gray-400 mb-6">
                  {activeModuleData?.subtitle}
                </p>
                <div className="bg-yellow-500/10 border border-yellow-500/30 rounded-xl p-6 max-w-2xl mx-auto">
                  <p className="text-yellow-400 text-sm font-semibold mb-2">
                    🚧 Coming Soon
                  </p>
                  <p className="text-gray-300 text-sm leading-relaxed">
                    Module ini sedang dalam tahap pengembangan dan akan segera tersedia. 
                    Saat ini fokus pada GESE (detection) dan NERE (public reporting).
                  </p>
                </div>
              </div>
            )}
          </div>
        </div>
      </div>

      {/* Floating Action Button - Scanner Status */}
      <div className="fixed bottom-8 right-8 z-50">
        <button className="relative group">
          <div className="absolute inset-0 bg-gradient-to-r from-red-500 to-purple-600 rounded-2xl blur-xl opacity-75 group-hover:opacity-100 transition-opacity animate-pulse" />
          <div className="relative bg-gradient-to-r from-red-600 to-purple-700 p-4 rounded-2xl flex items-center gap-3 border border-red-500/50">
            <Radio className="w-6 h-6 text-white animate-pulse" />
            <div className="text-left">
              <p className="text-white font-bold text-sm">System Active</p>
              <p className="text-white/80 text-xs">Monitoring 24/7</p>
            </div>
          </div>
        </button>
      </div>

      {/* Background Grid Effect */}
      <div className="fixed inset-0 pointer-events-none opacity-10 z-0">
        <div className="absolute inset-0" style={{
          backgroundImage: `
            linear-gradient(rgba(139, 92, 246, 0.1) 1px, transparent 1px),
            linear-gradient(90deg, rgba(139, 92, 246, 0.1) 1px, transparent 1px)
          `,
          backgroundSize: '50px 50px'
        }} />
      </div>
    </div>
  );
}

export default App;