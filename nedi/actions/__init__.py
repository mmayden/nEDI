"""Desktop automation actions for NEDI."""

from .open_app import open_app
from .focus_app import focus_app
from .close_app import close_app
from .windows import find_window, find_all_windows

__all__ = ["open_app", "focus_app", "close_app", "find_window", "find_all_windows"]
