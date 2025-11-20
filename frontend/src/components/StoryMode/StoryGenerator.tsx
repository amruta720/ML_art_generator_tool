import React, { useState } from 'react';
import { apiClient } from '../../services/api';
import { ImageStyle, StoryModeResponse } from '../../types';
import { StyleSelector } from '../common/StyleSelector';
import { LoadingSpinner } from '../common/LoadingSpinner';
import { StoryPanelComponent } from './StoryPanel';

export const StoryGenerator: React.FC = () => {
  const [storyIdea, setStoryIdea] = useState('');
  const [numPanels, setNumPanels] = useState(4);
  const [style, setStyle] = useState<ImageStyle | undefined>(undefined);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState<StoryModeResponse | null>(null);
  const [error, setError] = useState<string | null>(null);

  const handleGenerate = async () => {
    if (!storyIdea.trim()) {
      setError('Please enter a story idea');
      return;
    }

    if (numPanels < 2 || numPanels > 12) {
      setError('Number of panels must be between 2 and 12');
      return;
    }

    setLoading(true);
    setError(null);
    setResult(null);

    try {
      const response = await apiClient.generateStorybook({
        story_idea: storyIdea,
        num_panels: numPanels,
        style,
      });
      setResult(response);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to generate storybook');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="story-generator">
      <div className="input-section">
        <h2>Storybook Mode</h2>
        <p className="subtitle">Create a multi-panel visual story with AI</p>

        <div className="form-group">
          <label htmlFor="story-idea">Your story idea:</label>
          <textarea
            id="story-idea"
            value={storyIdea}
            onChange={(e) => setStoryIdea(e.target.value)}
            placeholder="e.g., a robot learning to paint"
            rows={3}
            disabled={loading}
          />
        </div>

        <div className="form-group">
          <label htmlFor="num-panels">Number of panels (2-12):</label>
          <input
            type="number"
            id="num-panels"
            value={numPanels}
            onChange={(e) => setNumPanels(parseInt(e.target.value) || 4)}
            min={2}
            max={12}
            disabled={loading}
          />
        </div>

        <StyleSelector value={style} onChange={setStyle} />

        <button onClick={handleGenerate} disabled={loading} className="btn-primary">
          {loading ? 'Creating Story...' : 'Generate Storybook'}
        </button>

        {error && <div className="error-message">{error}</div>}
      </div>

      {loading && (
        <LoadingSpinner message={`Creating ${numPanels}-panel story... This may take a few minutes.`} />
      )}

      {result && !loading && (
        <div className="result-section">
          <div className="story-header">
            <h3>{result.story_title}</h3>
            <div className="story-metadata">
              {result.style_applied && <span>Style: {result.style_applied}</span>}
              <span>Panels: {result.panels.length}</span>
              <span>Total Time: {result.total_generation_time.toFixed(2)}s</span>
            </div>
          </div>

          <div className="story-panels-grid">
            {result.panels.map((panel) => (
              <StoryPanelComponent key={panel.panel_number} panel={panel} />
            ))}
          </div>

          <div className="story-actions">
            <button onClick={() => window.print()} className="btn-secondary">
              Print Storybook
            </button>
            <button
              onClick={() => {
                setResult(null);
                setStoryIdea('');
              }}
              className="btn-secondary"
            >
              Create New Story
            </button>
          </div>
        </div>
      )}
    </div>
  );
};
