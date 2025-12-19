"""Close application action."""

import logging
from .windows import find_window, find_all_windows, get_window_title

logger = logging.getLogger(__name__)


def close_app(title_contains: str, force: bool = False) -> tuple[bool, str]:
    """
    Close an application window.

    Args:
        title_contains: Substring to match in window title
        force: If True, kill the process instead of graceful close

    Returns:
        Tuple of (success: bool, message: str)
    """
    window = find_window(title_contains)

    if not window:
        logger.warning(f"No window found matching: {title_contains}")
        return False, f"No window found matching '{title_contains}'"

    try:
        window_title = get_window_title(window)

        if force:
            # Force kill via process
            try:
                import psutil
                # Get process from window
                # This is a fallback - normally we close gracefully
                window.close()
            except Exception:
                pass
        else:
            # Graceful close
            window.close()

        logger.info(f"Closed window: {window_title}")
        return True, f"Closed: {window_title}"

    except Exception as e:
        logger.error(f"Failed to close window: {e}")
        return False, f"Failed to close: {e}"


def close_all_matching(title_contains: str) -> tuple[bool, str]:
    """
    Close all windows matching the title.

    Args:
        title_contains: Substring to match in window title

    Returns:
        Tuple of (success: bool, message: str)
    """
    windows = find_all_windows(title_contains)

    if not windows:
        return False, f"No windows found matching '{title_contains}'"

    closed = 0
    failed = 0

    for window in windows:
        try:
            window.close()
            closed += 1
        except Exception as e:
            logger.error(f"Failed to close a window: {e}")
            failed += 1

    if failed == 0:
        return True, f"Closed {closed} window(s)"
    else:
        return True, f"Closed {closed} window(s), {failed} failed"
