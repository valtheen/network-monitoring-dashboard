/** TypeScript types for the application */

export interface Server {
  id: number;
  name: string;
  ip_address: string;
  status: 'online' | 'offline' | 'warning';
  created_at: string;
}

export interface ServerStatus {
  id: number;
  name: string;
  ip: string;
  status: 'online' | 'offline' | 'warning';
  cpu: number;
  memory: number;
  uptime: string;
}

export interface Metric {
  id: number;
  server_id: number;
  timestamp: string;
  bandwidth_upload: number;
  bandwidth_download: number;
  latency: number;
  cpu_usage: number;
  memory_usage: number;
}

export interface Alert {
  id: number;
  server_id: number | null;
  type: 'critical' | 'warning' | 'info';
  message: string;
  timestamp: string;
  resolved: boolean;
}

export interface DashboardStats {
  current_bandwidth: number;
  network_latency: number;
  servers_online: number;
  total_servers: number;
  network_uptime: number;
  active_alerts: number;
}

export interface BandwidthData {
  time: string;
  upload: number;
  download: number;
}

export interface LatencyData {
  time: string;
  latency: number;
}

export interface TrafficData {
  name: string;
  value: number;
  color: string;
}

export interface WebSocketUpdate {
  type: string;
  timestamp: string;
  stats: {
    current_bandwidth: number;
    network_latency: number;
    servers_online: number;
    total_servers: number;
    network_uptime: number;
    active_alerts: number;
  };
  servers: ServerStatus[];
  alerts: Array<{
    id: number;
    type: string;
    message: string;
    time: string;
  }>;
}
