/** Hook for fetching network data */
import { useState, useEffect } from 'react';
import { apiClient } from '../services/api';
import {
  DashboardStats,
  ServerStatus,
  BandwidthData,
  LatencyData,
  TrafficData,
  Alert,
} from '../types';

export function useNetworkData(period: string = '24h') {
  const [stats, setStats] = useState<DashboardStats | null>(null);
  const [servers, setServers] = useState<ServerStatus[]>([]);
  const [bandwidthData, setBandwidthData] = useState<BandwidthData[]>([]);
  const [latencyData, setLatencyData] = useState<LatencyData[]>([]);
  const [trafficData, setTrafficData] = useState<TrafficData[]>([]);
  const [alerts, setAlerts] = useState<Alert[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const fetchData = async () => {
    try {
      setLoading(true);
      setError(null);

      const [
        statsData,
        serversData,
        bandwidthHistory,
        latencyHistory,
        trafficDistribution,
        alertsData,
      ] = await Promise.all([
        apiClient.getDashboardStats(),
        apiClient.getServers(),
        apiClient.getBandwidthHistory(period),
        apiClient.getLatencyHistory(period),
        apiClient.getTrafficDistribution(),
        apiClient.getAlerts(10, false),
      ]);

      setStats(statsData);
      
      // Fetch server statuses
      const serverStatuses = await Promise.all(
        serversData.map((server: any) =>
          apiClient.getServerStatus(server.id)
        )
      );
      setServers(serverStatuses);

      setBandwidthData(bandwidthHistory);
      setLatencyData(latencyHistory);
      setTrafficData(trafficDistribution);
      setAlerts(alertsData);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to fetch data');
      console.error('Error fetching network data:', err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchData();
    const interval = setInterval(fetchData, 30000); // Refresh every 30 seconds
    return () => clearInterval(interval);
  }, [period]);

  return {
    stats,
    servers,
    bandwidthData,
    latencyData,
    trafficData,
    alerts,
    loading,
    error,
    refetch: fetchData,
  };
}
