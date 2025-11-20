"""Pydantic models for request/response validation."""
from pydantic import BaseModel, Field
from typing import List, Optional
from enum import Enum


class ImageStyle(str, Enum):
    """Available image styles."""
    REALISTIC = "realistic"
    ARTISTIC = "artistic"
    ANIME = "anime"
    FANTASY = "fantasy"
    SCIFI = "sci-fi"
    WATERCOLOR = "watercolor"
    OIL_PAINTING = "oil painting"
    DIGITAL_ART = "digital art"


class ImageModeRequest(BaseModel):
    """Request model for single image generation."""
    prompt: str = Field(..., description="User's image description")
    style: Optional[ImageStyle] = Field(None, description="Desired image style")
    enhance_prompt: bool = Field(True, description="Use Prompt Stylist Agent")

    class Config:
        json_schema_extra = {
            "example": {
                "prompt": "a serene mountain lake at sunset",
                "style": "realistic",
                "enhance_prompt": True
            }
        }


class ImageModeResponse(BaseModel):
    """Response model for single image generation."""
    image_url: str = Field(..., description="URL to generated image")
    original_prompt: str = Field(..., description="Original user prompt")
    enhanced_prompt: str = Field(..., description="AI-enhanced prompt")
    style_applied: Optional[str] = Field(None, description="Style used")
    generation_time: float = Field(..., description="Time taken in seconds")


class StoryPanel(BaseModel):
    """A single panel in a storybook."""
    panel_number: int = Field(..., description="Panel sequence number")
    description: str = Field(..., description="Panel description")
    image_prompt: str = Field(..., description="Generated image prompt")
    image_url: Optional[str] = Field(None, description="Generated image URL")


class StoryModeRequest(BaseModel):
    """Request model for storybook generation."""
    story_idea: str = Field(..., description="Story concept or theme")
    num_panels: int = Field(4, ge=2, le=12, description="Number of panels (2-12)")
    style: Optional[ImageStyle] = Field(None, description="Consistent visual style")

    class Config:
        json_schema_extra = {
            "example": {
                "story_idea": "a robot learning to paint",
                "num_panels": 4,
                "style": "digital art"
            }
        }


class StoryModeResponse(BaseModel):
    """Response model for storybook generation."""
    story_title: str = Field(..., description="Generated story title")
    panels: List[StoryPanel] = Field(..., description="Story panels with images")
    style_applied: Optional[str] = Field(None, description="Style used")
    total_generation_time: float = Field(..., description="Total time in seconds")


class RevisionRequest(BaseModel):
    """Request model for image revision."""
    original_prompt: str = Field(..., description="Original prompt")
    feedback: str = Field(..., description="User feedback for revision")
    style: Optional[ImageStyle] = Field(None, description="Desired style")

    class Config:
        json_schema_extra = {
            "example": {
                "original_prompt": "a serene mountain lake at sunset",
                "feedback": "make it more dramatic with stormy clouds",
                "style": "realistic"
            }
        }


class HealthResponse(BaseModel):
    """Health check response."""
    status: str = Field(..., description="Service status")
    models_loaded: bool = Field(..., description="Whether AI models are loaded")
