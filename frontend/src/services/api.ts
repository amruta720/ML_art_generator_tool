/**
 * API client for communicating with the backend
 */
import {
  ImageModeRequest,
  ImageModeResponse,
  StoryModeRequest,
  StoryModeResponse,
  RevisionRequest,
  HealthResponse,
} from '../types';

const API_BASE_URL = '/api';

class ApiClient {
  private async request<T>(
    endpoint: string,
    options: RequestInit = {}
  ): Promise<T> {
    const url = `${API_BASE_URL}${endpoint}`;
    const config: RequestInit = {
      ...options,
      headers: {
        'Content-Type': 'application/json',
        ...options.headers,
      },
    };

    const response = await fetch(url, config);

    if (!response.ok) {
      const error = await response.json().catch(() => ({
        detail: response.statusText,
      }));
      throw new Error(error.detail || 'API request failed');
    }

    return response.json();
  }

  async checkHealth(): Promise<HealthResponse> {
    return this.request<HealthResponse>('/health');
  }

  async generateImage(
    request: ImageModeRequest
  ): Promise<ImageModeResponse> {
    return this.request<ImageModeResponse>('/image-mode', {
      method: 'POST',
      body: JSON.stringify(request),
    });
  }

  async generateStorybook(
    request: StoryModeRequest
  ): Promise<StoryModeResponse> {
    return this.request<StoryModeResponse>('/story-mode', {
      method: 'POST',
      body: JSON.stringify(request),
    });
  }

  async reviseImage(
    request: RevisionRequest
  ): Promise<ImageModeResponse> {
    return this.request<ImageModeResponse>('/revise', {
      method: 'POST',
      body: JSON.stringify(request),
    });
  }
}

export const apiClient = new ApiClient();
