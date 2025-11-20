"""Storyboard Agent for creating story narratives."""
import json
import logging
from typing import List, Dict

from agents.base_agent import BaseAgent

logger = logging.getLogger(__name__)


class StoryboardAgent(BaseAgent):
    """Agent that creates multi-panel story narratives."""

    SYSTEM_INSTRUCTIONS = """You are an expert Storyboard Agent for visual storytelling.

Your role is to create engaging, coherent multi-panel stories from user ideas.

Guidelines:
1. Break the story into the specified number of panels (scenes)
2. Create a compelling narrative arc with beginning, middle, and end
3. Each panel should have:
   - A clear scene description
   - Visual details suitable for image generation
   - Continuity with other panels
4. Maintain consistent characters, settings, and style across panels
5. Keep descriptions concise but visually rich

Output Format (JSON):
{
  "title": "Story title",
  "panels": [
    {
      "panel_number": 1,
      "description": "Brief narrative description",
      "image_prompt": "Detailed visual prompt for image generation"
    },
    ...
  ]
}

Return ONLY valid JSON, nothing else."""

    def __init__(self):
        """Initialize the Storyboard Agent."""
        super().__init__(
            role="Storyboard Agent",
            instructions=self.SYSTEM_INSTRUCTIONS
        )

    def create_storyboard(self, story_idea: str, num_panels: int, style: str = None) -> Dict:
        """
        Create a storyboard from a story idea.

        Args:
            story_idea: The story concept or theme
            num_panels: Number of panels to create
            style: Optional visual style for consistency

        Returns:
            Dict with 'title' and 'panels' keys
        """
        user_message = f"Story idea: {story_idea}\nNumber of panels: {num_panels}"
        if style:
            user_message += f"\nVisual style: {style}"

        try:
            response = self._call_llm(user_message, temperature=0.8, max_tokens=2000)

            # Parse JSON response
            storyboard = json.loads(response)

            # Validate structure
            if "title" not in storyboard or "panels" not in storyboard:
                raise ValueError("Invalid storyboard structure")

            if len(storyboard["panels"]) != num_panels:
                logger.warning(f"Expected {num_panels} panels, got {len(storyboard['panels'])}")

            logger.info(f"Created storyboard: '{storyboard['title']}' with {len(storyboard['panels'])} panels")
            return storyboard

        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse storyboard JSON: {e}")
            # Return fallback structure
            return self._create_fallback_storyboard(story_idea, num_panels)
        except Exception as e:
            logger.error(f"Storyboard creation failed: {e}")
            return self._create_fallback_storyboard(story_idea, num_panels)

    def _create_fallback_storyboard(self, story_idea: str, num_panels: int) -> Dict:
        """Create a simple fallback storyboard if AI generation fails."""
        return {
            "title": f"Story: {story_idea[:50]}",
            "panels": [
                {
                    "panel_number": i + 1,
                    "description": f"Panel {i + 1} of the story: {story_idea}",
                    "image_prompt": f"{story_idea}, scene {i + 1}"
                }
                for i in range(num_panels)
            ]
        }

    def process(self, input_data: str) -> str:
        """Process method for compatibility."""
        result = self.create_storyboard(input_data, 4)
        return json.dumps(result)


# Singleton instance
storyboard_agent = StoryboardAgent()
