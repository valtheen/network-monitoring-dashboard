import React, { useState, useEffect } from 'react';
import { Activity, Wifi, Server, AlertTriangle, CheckCircle, XCircle, TrendingUp, TrendingDown, Download, Settings } from 'lucide-react';
import { AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, PieChart, Pie, Cell } from 'recharts';
import { useWebSocket } from '../hooks/useWebSocket';
import { useNetworkData } from '../hooks/useNetworkData';
import { ServerStatus, Alert } from '../types';
import ServerManagement from './ServerManagement';
import { exportToCSV, exportToJSON } from '../utils/export';
import { apiClient } from '../services/api';

const Dashboard = () => {
  const [currentTime, setCurrentTime] = useState(new Date());
  const [selectedPeriod, setSelectedPeriod] = useState('24h');
  const [showServerManagement, setShowServerManagement] = useState(false);
  const [serverList, setServerList] = useState<any[]>([]);
  
  // Use WebSocket for real-time updates
  const { data: wsData, isConnected } = useWebSocket();
  
  // Use network data hook
  const {
    stats,
    servers,
    bandwidthData,
    latencyData,
    trafficData,
    alerts,
    loading,
    error,
    refetch,
  } = useNetworkData(selectedPeriod);

  // Fetch server list
  useEffect(() => {
    const fetchServers = async () => {
      try {
        const servers = await apiClient.getServers();
        setServerList(servers);
      } catch (err) {
        console.error('Error fetching servers:', err);
      }
    };
    fetchServers();
  }, []);

  const handleExportData = async () => {
    try {
      const metrics = await apiClient.getMetrics(selectedPeriod);
      if (metrics && metrics.length > 0) {
        exportToCSV(metrics, `network-metrics-${selectedPeriod}-${new Date().toISOString().split('T')[0]}`);
      } else {
        alert('No data available to export');
      }
    } catch (err) {
      alert('Failed to export data');
      console.error(err);
    }
  };


  const handleServerAdded = async () => {
    await refetch();
    const servers = await apiClient.getServers();
    setServerList(servers);
  };

  const handleServerDeleted = async () => {
    await refetch();
    const servers = await apiClient.getServers();
    setServerList(servers);
  };

  useEffect(() => {
    const timer = setInterval(() => setCurrentTime(new Date()), 1000);
    return () => clearInterval(timer);
  }, []);

  // Update data when WebSocket receives updates
  useEffect(() => {
    if (wsData) {
      // WebSocket data will be used to update the UI in real-time
      // The useNetworkData hook will still handle initial data loading
    }
  }, [wsData]);

  // Use WebSocket data if available, otherwise use fetched data
  const displayStats = wsData?.stats || stats;
  const displayServers = wsData?.servers || servers;
  const displayAlerts = wsData?.alerts || alerts;

  const getStatusIcon = (status: string) => {
    switch(status) {
      case 'online': return <CheckCircle className="w-5 h-5 text-green-500" />;
      case 'warning': return <AlertTriangle className="w-5 h-5 text-yellow-500" />;
      case 'offline': return <XCircle className="w-5 h-5 text-red-500" />;
      default: return null;
    }
  };

  const getAlertColor = (type: string) => {
    switch(type) {
      case 'critical': return 'bg-red-500/10 border-red-500 text-red-500';
      case 'warning': return 'bg-yellow-500/10 border-yellow-500 text-yellow-500';
      case 'info': return 'bg-blue-500/10 border-blue-500 text-blue-500';
      default: return 'bg-gray-500/10 border-gray-500 text-gray-500';
    }
  };

  const formatTimeAgo = (timestamp: string) => {
    const date = new Date(timestamp);
    const now = new Date();
    const diffMs = now.getTime() - date.getTime();
    const diffMins = Math.floor(diffMs / 60000);
    const diffHours = Math.floor(diffMs / 3600000);
    
    if (diffMins < 1) return 'Just now';
    if (diffMins < 60) return `${diffMins} minute${diffMins > 1 ? 's' : ''} ago`;
    if (diffHours < 24) return `${diffHours} hour${diffHours > 1 ? 's' : ''} ago`;
    return `${Math.floor(diffHours / 24)} day${Math.floor(diffHours / 24) > 1 ? 's' : ''} ago`;
  };

  if (loading && !displayStats) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-slate-900 via-slate-800 to-slate-900 text-white flex items-center justify-center">
        <div className="text-xl">Loading...</div>
      </div>
    );
  }

  if (error && !displayStats) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-slate-900 via-slate-800 to-slate-900 text-white flex items-center justify-center">
        <div className="text-xl text-red-400">Error: {error}</div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 via-slate-800 to-slate-900 text-white p-6">
      {/* Header */}
      <div className="mb-8">
        <div className="flex justify-between items-start">
          <div>
            <h1 className="text-4xl font-bold bg-gradient-to-r from-blue-400 to-purple-500 bg-clip-text text-transparent mb-2">
              Network Monitoring Dashboard
            </h1>
            <p className="text-slate-400">Real-time network performance and server monitoring</p>
            {isConnected && (
              <div className="mt-2 flex items-center gap-2">
                <div className="w-2 h-2 bg-green-500 rounded-full animate-pulse"></div>
                <span className="text-xs text-green-400">Connected (Real-time)</span>
              </div>
            )}
          </div>
          <div className="flex items-center gap-4">
            <div className="text-right">
              <div className="text-2xl font-mono text-blue-400">
                {currentTime.toLocaleTimeString()}
              </div>
              <div className="text-sm text-slate-400">
                {currentTime.toLocaleDateString('id-ID', { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' })}
              </div>
            </div>
            <div className="flex gap-2">
              <button
                onClick={() => setShowServerManagement(!showServerManagement)}
                className="bg-slate-700 hover:bg-slate-600 border border-slate-600 rounded-lg px-4 py-2 text-sm font-semibold transition-colors flex items-center gap-2"
              >
                <Settings className="w-4 h-4" />
                Servers
              </button>
              <button
                onClick={handleExportData}
                className="bg-slate-700 hover:bg-slate-600 border border-slate-600 rounded-lg px-4 py-2 text-sm font-semibold transition-colors flex items-center gap-2"
              >
                <Download className="w-4 h-4" />
                Export
              </button>
            </div>
          </div>
        </div>
      </div>

      {/* Server Management Panel */}
      {showServerManagement && (
        <div className="mb-8 bg-slate-800/50 backdrop-blur-sm border border-slate-700 rounded-xl p-6">
          <ServerManagement
            servers={serverList}
            onServerAdded={handleServerAdded}
            onServerDeleted={handleServerDeleted}
          />
        </div>
      )}

      {/* Stats Cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
        <div className="bg-gradient-to-br from-blue-500/20 to-blue-600/20 backdrop-blur-sm border border-blue-500/30 rounded-xl p-6 hover:shadow-lg hover:shadow-blue-500/20 transition-all">
          <div className="flex items-center justify-between mb-4">
            <Wifi className="w-10 h-10 text-blue-400" />
            <TrendingUp className="w-5 h-5 text-green-400" />
          </div>
          <div className="text-3xl font-bold mb-1">
            {displayStats ? `${displayStats.current_bandwidth.toFixed(1)} Mbps` : '0 Mbps'}
          </div>
          <div className="text-sm text-slate-400">Current Bandwidth</div>
          <div className="mt-2 text-xs text-green-400">↑ Real-time monitoring</div>
        </div>

        <div className="bg-gradient-to-br from-purple-500/20 to-purple-600/20 backdrop-blur-sm border border-purple-500/30 rounded-xl p-6 hover:shadow-lg hover:shadow-purple-500/20 transition-all">
          <div className="flex items-center justify-between mb-4">
            <Activity className="w-10 h-10 text-purple-400" />
            <TrendingDown className="w-5 h-5 text-green-400" />
          </div>
          <div className="text-3xl font-bold mb-1">
            {displayStats ? `${displayStats.network_latency.toFixed(1)}ms` : '0ms'}
          </div>
          <div className="text-sm text-slate-400">Network Latency</div>
          <div className="mt-2 text-xs text-green-400">↓ Live updates</div>
        </div>

        <div className="bg-gradient-to-br from-green-500/20 to-green-600/20 backdrop-blur-sm border border-green-500/30 rounded-xl p-6 hover:shadow-lg hover:shadow-green-500/20 transition-all">
          <div className="flex items-center justify-between mb-4">
            <Server className="w-10 h-10 text-green-400" />
            <div className="text-green-400 text-sm font-semibold">
              {displayStats ? `${displayStats.servers_online}/${displayStats.total_servers}` : '0/0'}
            </div>
          </div>
          <div className="text-3xl font-bold mb-1">
            {displayStats && displayStats.total_servers > 0
              ? `${Math.round((displayStats.servers_online / displayStats.total_servers) * 100)}%`
              : '0%'}
          </div>
          <div className="text-sm text-slate-400">Servers Online</div>
          <div className="mt-2 text-xs text-red-400">
            {displayStats ? `${displayStats.total_servers - displayStats.servers_online} server${displayStats.total_servers - displayStats.servers_online !== 1 ? 's' : ''} offline` : 'No servers'}
          </div>
        </div>

        <div className="bg-gradient-to-br from-orange-500/20 to-orange-600/20 backdrop-blur-sm border border-orange-500/30 rounded-xl p-6 hover:shadow-lg hover:shadow-orange-500/20 transition-all">
          <div className="flex items-center justify-between mb-4">
            <AlertTriangle className="w-10 h-10 text-orange-400" />
            <div className="text-orange-400 text-sm font-semibold">
              {displayStats ? displayStats.active_alerts : 0}
            </div>
          </div>
          <div className="text-3xl font-bold mb-1">
            {displayStats ? `${displayStats.network_uptime.toFixed(1)}%` : '0%'}
          </div>
          <div className="text-sm text-slate-400">Network Uptime</div>
          <div className="mt-2 text-xs text-orange-400">
            {displayStats ? `${displayStats.active_alerts} active alert${displayStats.active_alerts !== 1 ? 's' : ''}` : 'No alerts'}
          </div>
        </div>
      </div>

      {/* Charts Section */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6 mb-8">
        {/* Bandwidth Usage */}
        <div className="lg:col-span-2 bg-slate-800/50 backdrop-blur-sm border border-slate-700 rounded-xl p-6">
          <div className="flex justify-between items-center mb-6">
            <h2 className="text-xl font-semibold">Bandwidth Usage</h2>
            <select 
              value={selectedPeriod}
              onChange={(e) => setSelectedPeriod(e.target.value)}
              className="bg-slate-700 border border-slate-600 rounded-lg px-3 py-1 text-sm text-white"
            >
              <option value="1h">Last Hour</option>
              <option value="24h">Last 24 Hours</option>
              <option value="7d">Last 7 Days</option>
              <option value="30d">Last 30 Days</option>
            </select>
          </div>
          <ResponsiveContainer width="100%" height={300}>
            <AreaChart data={bandwidthData}>
              <defs>
                <linearGradient id="colorUpload" x1="0" y1="0" x2="0" y2="1">
                  <stop offset="5%" stopColor="#3b82f6" stopOpacity={0.3}/>
                  <stop offset="95%" stopColor="#3b82f6" stopOpacity={0}/>
                </linearGradient>
                <linearGradient id="colorDownload" x1="0" y1="0" x2="0" y2="1">
                  <stop offset="5%" stopColor="#8b5cf6" stopOpacity={0.3}/>
                  <stop offset="95%" stopColor="#8b5cf6" stopOpacity={0}/>
                </linearGradient>
              </defs>
              <CartesianGrid strokeDasharray="3 3" stroke="#374151" />
              <XAxis dataKey="time" stroke="#9ca3af" />
              <YAxis stroke="#9ca3af" />
              <Tooltip 
                contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #334155', borderRadius: '8px' }}
                labelStyle={{ color: '#e2e8f0' }}
              />
              <Area type="monotone" dataKey="upload" stroke="#3b82f6" fillOpacity={1} fill="url(#colorUpload)" />
              <Area type="monotone" dataKey="download" stroke="#8b5cf6" fillOpacity={1} fill="url(#colorDownload)" />
            </AreaChart>
          </ResponsiveContainer>
          <div className="flex justify-center gap-6 mt-4">
            <div className="flex items-center gap-2">
              <div className="w-3 h-3 bg-blue-500 rounded-full"></div>
              <span className="text-sm text-slate-400">Upload</span>
            </div>
            <div className="flex items-center gap-2">
              <div className="w-3 h-3 bg-purple-500 rounded-full"></div>
              <span className="text-sm text-slate-400">Download</span>
            </div>
          </div>
        </div>

        {/* Traffic Distribution */}
        <div className="bg-slate-800/50 backdrop-blur-sm border border-slate-700 rounded-xl p-6">
          <h2 className="text-xl font-semibold mb-6">Traffic Distribution</h2>
          <ResponsiveContainer width="100%" height={300}>
            <PieChart>
              <Pie
                data={trafficData}
                cx="50%"
                cy="50%"
                innerRadius={60}
                outerRadius={100}
                paddingAngle={5}
                dataKey="value"
              >
                {trafficData.map((entry, index) => (
                  <Cell key={`cell-${index}`} fill={entry.color} />
                ))}
              </Pie>
              <Tooltip 
                contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #334155', borderRadius: '8px' }}
              />
            </PieChart>
          </ResponsiveContainer>
          <div className="mt-4 space-y-2">
            {trafficData.map((item, index) => (
              <div key={index} className="flex justify-between items-center">
                <div className="flex items-center gap-2">
                  <div className="w-3 h-3 rounded-full" style={{ backgroundColor: item.color }}></div>
                  <span className="text-sm text-slate-400">{item.name}</span>
                </div>
                <span className="text-sm font-semibold">{item.value.toFixed(1)}%</span>
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* Server Status & Alerts */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Server Status */}
        <div className="lg:col-span-2 bg-slate-800/50 backdrop-blur-sm border border-slate-700 rounded-xl p-6">
          <h2 className="text-xl font-semibold mb-6">Server Status</h2>
          <div className="space-y-3">
            {displayServers && displayServers.length > 0 ? (
              displayServers.map((server: ServerStatus) => (
                <div key={server.id} className="bg-slate-700/50 border border-slate-600 rounded-lg p-4 hover:bg-slate-700 transition-all">
                  <div className="flex items-center justify-between mb-3">
                    <div className="flex items-center gap-3">
                      {getStatusIcon(server.status)}
                      <div>
                        <div className="font-semibold">{server.name}</div>
                        <div className="text-xs text-slate-400">{server.ip}</div>
                      </div>
                    </div>
                    <div className="text-right">
                      <div className="text-sm text-slate-400">Uptime</div>
                      <div className="font-semibold">{server.uptime}</div>
                    </div>
                  </div>
                  <div className="grid grid-cols-2 gap-4">
                    <div>
                      <div className="flex justify-between text-xs text-slate-400 mb-1">
                        <span>CPU</span>
                        <span>{server.cpu.toFixed(1)}%</span>
                      </div>
                      <div className="w-full bg-slate-600 rounded-full h-2">
                        <div 
                          className={`h-2 rounded-full ${server.cpu > 90 ? 'bg-red-500' : server.cpu > 70 ? 'bg-yellow-500' : 'bg-green-500'}`}
                          style={{ width: `${Math.min(server.cpu, 100)}%` }}
                        ></div>
                      </div>
                    </div>
                    <div>
                      <div className="flex justify-between text-xs text-slate-400 mb-1">
                        <span>Memory</span>
                        <span>{server.memory.toFixed(1)}%</span>
                      </div>
                      <div className="w-full bg-slate-600 rounded-full h-2">
                        <div 
                          className={`h-2 rounded-full ${server.memory > 90 ? 'bg-red-500' : server.memory > 70 ? 'bg-yellow-500' : 'bg-green-500'}`}
                          style={{ width: `${Math.min(server.memory, 100)}%` }}
                        ></div>
                      </div>
                    </div>
                  </div>
                </div>
              ))
            ) : (
              <div className="text-center text-slate-400 py-8">No servers configured</div>
            )}
          </div>
        </div>

        {/* Recent Alerts */}
        <div className="bg-slate-800/50 backdrop-blur-sm border border-slate-700 rounded-xl p-6">
          <h2 className="text-xl font-semibold mb-6">Recent Alerts</h2>
          <div className="space-y-3">
            {displayAlerts && displayAlerts.length > 0 ? (
              displayAlerts.map((alert: any) => (
                <div key={alert.id} className={`border rounded-lg p-4 ${getAlertColor(alert.type)}`}>
                  <div className="font-semibold text-sm mb-1">{alert.message}</div>
                  <div className="text-xs opacity-70">
                    {typeof alert.time === 'string' ? formatTimeAgo(alert.time) : formatTimeAgo(alert.timestamp || '')}
                  </div>
                </div>
              ))
            ) : (
              <div className="text-center text-slate-400 py-4">No alerts</div>
            )}
          </div>
          <button 
            onClick={() => refetch()}
            className="w-full mt-4 bg-slate-700 hover:bg-slate-600 border border-slate-600 rounded-lg py-2 text-sm font-semibold transition-colors"
          >
            Refresh Alerts
          </button>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
