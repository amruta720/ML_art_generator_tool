/**
 * TypeScript types matching backend schemas
 */

export enum ImageStyle {
  REALISTIC = 'realistic',
  ARTISTIC = 'artistic',
  ANIME = 'anime',
  FANTASY = 'fantasy',
  SCIFI = 'sci-fi',
  WATERCOLOR = 'watercolor',
  OIL_PAINTING = 'oil painting',
  DIGITAL_ART = 'digital art',
}

export interface ImageModeRequest {
  prompt: string;
  style?: ImageStyle;
  enhance_prompt?: boolean;
}

export interface ImageModeResponse {
  image_url: string;
  original_prompt: string;
  enhanced_prompt: string;
  style_applied?: string;
  generation_time: number;
}

export interface StoryPanel {
  panel_number: number;
  description: string;
  image_prompt: string;
  image_url?: string;
}

export interface StoryModeRequest {
  story_idea: string;
  num_panels: number;
  style?: ImageStyle;
}

export interface StoryModeResponse {
  story_title: string;
  panels: StoryPanel[];
  style_applied?: string;
  total_generation_time: number;
}

export interface RevisionRequest {
  original_prompt: string;
  feedback: string;
  style?: ImageStyle;
}

export interface HealthResponse {
  status: string;
  models_loaded: boolean;
}
