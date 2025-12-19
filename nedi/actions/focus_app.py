"""Focus/bring to front application action."""

import logging
from .windows import find_window, get_window_title

logger = logging.getLogger(__name__)


def focus_app(title_contains: str) -> tuple[bool, str]:
    """
    Bring an application window to the foreground.

    Args:
        title_contains: Substring to match in window title

    Returns:
        Tuple of (success: bool, message: str)
    """
    window = find_window(title_contains)

    if not window:
        logger.warning(f"No window found matching: {title_contains}")
        return False, f"No window found matching '{title_contains}'"

    try:
        window_title = get_window_title(window)

        # Restore if minimized
        if window.is_minimized():
            window.restore()

        # Bring to front
        window.set_focus()

        logger.info(f"Focused window: {window_title}")
        return True, f"Focused: {window_title}"

    except Exception as e:
        logger.error(f"Failed to focus window: {e}")
        return False, f"Failed to focus: {e}"
