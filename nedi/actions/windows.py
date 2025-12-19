"""Window management helpers using pywinauto."""

from typing import Optional
import logging

try:
    from pywinauto import Desktop
    PYWINAUTO_AVAILABLE = True
except ImportError:
    PYWINAUTO_AVAILABLE = False

logger = logging.getLogger(__name__)


def find_window(title_contains: str) -> Optional[object]:
    """
    Find a window by partial title match.

    Args:
        title_contains: Substring to search for in window titles

    Returns:
        Window object if found, None otherwise
    """
    if not PYWINAUTO_AVAILABLE:
        logger.error("pywinauto not available")
        return None

    title_lower = title_contains.lower()

    try:
        desktop = Desktop(backend="uia")
        for window in desktop.windows():
            try:
                window_title = window.window_text() or ""
                if title_lower in window_title.lower():
                    return window
            except Exception:
                continue
    except Exception as e:
        logger.error(f"Error finding window: {e}")

    return None


def find_all_windows(title_contains: str) -> list:
    """
    Find all windows matching a partial title.

    Args:
        title_contains: Substring to search for in window titles

    Returns:
        List of matching window objects
    """
    if not PYWINAUTO_AVAILABLE:
        logger.error("pywinauto not available")
        return []

    title_lower = title_contains.lower()
    matches = []

    try:
        desktop = Desktop(backend="uia")
        for window in desktop.windows():
            try:
                window_title = window.window_text() or ""
                if title_lower in window_title.lower():
                    matches.append(window)
            except Exception:
                continue
    except Exception as e:
        logger.error(f"Error finding windows: {e}")

    return matches


def get_window_title(window) -> str:
    """Safely get window title."""
    try:
        return window.window_text() or "Unknown"
    except Exception:
        return "Unknown"
