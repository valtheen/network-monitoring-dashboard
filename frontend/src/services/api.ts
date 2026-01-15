/** API client for backend communication */

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

export interface ApiResponse<T> {
  data?: T;
  error?: string;
}

class ApiClient {
  private baseUrl: string;

  constructor(baseUrl: string) {
    this.baseUrl = baseUrl;
  }

  private async request<T>(
    endpoint: string,
    options: RequestInit = {}
  ): Promise<T> {
    const url = `${this.baseUrl}${endpoint}`;
    const response = await fetch(url, {
      ...options,
      headers: {
        'Content-Type': 'application/json',
        ...options.headers,
      },
    });

    if (!response.ok) {
      throw new Error(`API error: ${response.statusText}`);
    }

    return response.json();
  }

  // Servers
  async getServers() {
    return this.request<any[]>('/api/servers');
  }

  async createServer(name: string, ipAddress: string) {
    return this.request<any>('/api/servers', {
      method: 'POST',
      body: JSON.stringify({ name, ip_address: ipAddress }),
    });
  }

  async deleteServer(serverId: number) {
    return this.request<any>(`/api/servers/${serverId}`, {
      method: 'DELETE',
    });
  }

  async getServerStatus(serverId: number) {
    return this.request<any>(`/api/servers/${serverId}/status`);
  }

  // Metrics
  async getMetrics(period: string = '24h', serverId?: number) {
    const params = new URLSearchParams({ period });
    if (serverId) {
      params.append('server_id', serverId.toString());
    }
    return this.request<any[]>(`/api/metrics?${params}`);
  }

  async getBandwidthHistory(period: string = '24h', serverId?: number) {
    const params = new URLSearchParams({ period });
    if (serverId) {
      params.append('server_id', serverId.toString());
    }
    return this.request<any[]>(`/api/bandwidth-history?${params}`);
  }

  async getLatencyHistory(period: string = '24h', serverId?: number) {
    const params = new URLSearchParams({ period });
    if (serverId) {
      params.append('server_id', serverId.toString());
    }
    return this.request<any[]>(`/api/latency-history?${params}`);
  }

  // Stats
  async getDashboardStats() {
    return this.request<any>('/api/stats');
  }

  // Alerts
  async getAlerts(limit: number = 10, resolved: boolean = false) {
    const params = new URLSearchParams({
      limit: limit.toString(),
      resolved: resolved.toString(),
    });
    return this.request<any[]>(`/api/alerts?${params}`);
  }

  // Traffic
  async getTrafficDistribution() {
    return this.request<any[]>('/api/traffic-distribution');
  }
}

export const apiClient = new ApiClient(API_BASE_URL);
