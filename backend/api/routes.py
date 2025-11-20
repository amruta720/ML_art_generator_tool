"""FastAPI routes for Image Mode and Storybook Mode."""
from fastapi import APIRouter, HTTPException
import time
import logging
from typing import List

from models.schemas import (
    ImageModeRequest,
    ImageModeResponse,
    StoryModeRequest,
    StoryModeResponse,
    RevisionRequest,
    HealthResponse,
    StoryPanel
)
from services.image_generator import image_generator
from agents.prompt_stylist_agent import prompt_stylist
from agents.storyboard_agent import storyboard_agent
from agents.revision_agent import revision_agent
from core.exceptions import AIGenerationError, ModelNotLoadedError

logger = logging.getLogger(__name__)

router = APIRouter()


@router.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint."""
    return HealthResponse(
        status="healthy",
        models_loaded=image_generator.is_loaded()
    )


@router.post("/image-mode", response_model=ImageModeResponse)
async def generate_single_image(request: ImageModeRequest):
    """
    Generate a single image from a prompt (Image Mode).

    This endpoint:
    1. Optionally enhances the prompt using Prompt Stylist Agent
    2. Generates an image using Stable Diffusion
    3. Returns the image URL and metadata
    """
    try:
        start_time = time.time()
        logger.info(f"Image Mode request: {request.prompt[:100]}")

        # Step 1: Enhance prompt if requested
        if request.enhance_prompt:
            enhanced_prompt = prompt_stylist.enhance_prompt(
                request.prompt,
                request.style.value if request.style else None
            )
        else:
            enhanced_prompt = request.prompt

        # Step 2: Generate image
        image_url = image_generator.generate_image(
            prompt=enhanced_prompt,
            num_inference_steps=50,
            guidance_scale=7.5
        )

        generation_time = time.time() - start_time

        return ImageModeResponse(
            image_url=image_url,
            original_prompt=request.prompt,
            enhanced_prompt=enhanced_prompt,
            style_applied=request.style.value if request.style else None,
            generation_time=generation_time
        )

    except ModelNotLoadedError:
        raise HTTPException(status_code=503, detail="Model not loaded. Please wait.")
    except AIGenerationError as e:
        raise HTTPException(status_code=500, detail=f"Image generation failed: {str(e)}")
    except Exception as e:
        logger.error(f"Unexpected error in image-mode: {e}")
        raise HTTPException(status_code=500, detail=f"Internal error: {str(e)}")


@router.post("/story-mode", response_model=StoryModeResponse)
async def generate_storybook(request: StoryModeRequest):
    """
    Generate a multi-panel storybook (Story Mode).

    This endpoint:
    1. Uses Storyboard Agent to create story narrative
    2. Enhances each panel's prompt using Prompt Stylist Agent
    3. Generates images for all panels
    4. Returns complete storybook with images
    """
    try:
        start_time = time.time()
        logger.info(f"Story Mode request: {request.story_idea[:100]}, panels: {request.num_panels}")

        # Step 1: Create storyboard
        storyboard = storyboard_agent.create_storyboard(
            story_idea=request.story_idea,
            num_panels=request.num_panels,
            style=request.style.value if request.style else None
        )

        story_title = storyboard["title"]
        panels: List[StoryPanel] = []

        # Step 2: Generate images for each panel
        for panel_data in storyboard["panels"]:
            # Enhance the image prompt
            enhanced_prompt = prompt_stylist.enhance_prompt(
                panel_data["image_prompt"],
                request.style.value if request.style else None
            )

            # Generate image
            image_url = image_generator.generate_image(
                prompt=enhanced_prompt,
                num_inference_steps=50,
                guidance_scale=7.5
            )

            # Create panel
            panel = StoryPanel(
                panel_number=panel_data["panel_number"],
                description=panel_data["description"],
                image_prompt=enhanced_prompt,
                image_url=image_url
            )
            panels.append(panel)

        total_time = time.time() - start_time

        return StoryModeResponse(
            story_title=story_title,
            panels=panels,
            style_applied=request.style.value if request.style else None,
            total_generation_time=total_time
        )

    except ModelNotLoadedError:
        raise HTTPException(status_code=503, detail="Model not loaded. Please wait.")
    except AIGenerationError as e:
        raise HTTPException(status_code=500, detail=f"Image generation failed: {str(e)}")
    except Exception as e:
        logger.error(f"Unexpected error in story-mode: {e}")
        raise HTTPException(status_code=500, detail=f"Internal error: {str(e)}")


@router.post("/revise", response_model=ImageModeResponse)
async def revise_image(request: RevisionRequest):
    """
    Revise an image based on feedback (uses Revision Agent).

    This endpoint:
    1. Uses Revision Agent to create revised prompt from feedback
    2. Generates new image with revised prompt
    3. Returns the new image and metadata
    """
    try:
        start_time = time.time()
        logger.info(f"Revision request: {request.feedback[:100]}")

        # Step 1: Create revised prompt
        revised_prompt = revision_agent.revise_prompt(
            original_prompt=request.original_prompt,
            feedback=request.feedback,
            style=request.style.value if request.style else None
        )

        # Step 2: Generate image with revised prompt
        image_url = image_generator.generate_image(
            prompt=revised_prompt,
            num_inference_steps=50,
            guidance_scale=7.5
        )

        generation_time = time.time() - start_time

        return ImageModeResponse(
            image_url=image_url,
            original_prompt=request.original_prompt,
            enhanced_prompt=revised_prompt,
            style_applied=request.style.value if request.style else None,
            generation_time=generation_time
        )

    except ModelNotLoadedError:
        raise HTTPException(status_code=503, detail="Model not loaded. Please wait.")
    except AIGenerationError as e:
        raise HTTPException(status_code=500, detail=f"Image generation failed: {str(e)}")
    except Exception as e:
        logger.error(f"Unexpected error in revise: {e}")
        raise HTTPException(status_code=500, detail=f"Internal error: {str(e)}")
