import React from 'react';
import { StoryPanel as StoryPanelType } from '../../types';

interface StoryPanelProps {
  panel: StoryPanelType;
  loading?: boolean;
}

export const StoryPanelComponent: React.FC<StoryPanelProps> = ({ panel, loading = false }) => {
  return (
    <div className="story-panel">
      <div className="panel-header">
        <span className="panel-number">Panel {panel.panel_number}</span>
      </div>

      {loading ? (
        <div className="panel-loading">
          <div className="spinner-small"></div>
          <p>Generating...</p>
        </div>
      ) : panel.image_url ? (
        <img src={panel.image_url} alt={`Panel ${panel.panel_number}`} className="panel-image" />
      ) : (
        <div className="panel-placeholder">Image will appear here</div>
      )}

      <div className="panel-details">
        <p className="panel-description">{panel.description}</p>
        {panel.image_prompt && (
          <details className="panel-prompt">
            <summary>View Image Prompt</summary>
            <p>{panel.image_prompt}</p>
          </details>
        )}
      </div>
    </div>
  );
};
