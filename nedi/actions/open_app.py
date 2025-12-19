"""Open/launch application action."""

import subprocess
import logging
from pathlib import Path

logger = logging.getLogger(__name__)


def open_app(launch_cmd: str) -> tuple[bool, str]:
    """
    Launch an application.

    Args:
        launch_cmd: Path to executable or command to run

    Returns:
        Tuple of (success: bool, message: str)
    """
    try:
        # Check if it's a path and if it exists
        if "\\" in launch_cmd or "/" in launch_cmd:
            path = Path(launch_cmd)
            if not path.exists():
                return False, f"Executable not found: {launch_cmd}"

        # Launch the process (detached from NEDI)
        subprocess.Popen(
            launch_cmd,
            shell=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            creationflags=subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP
        )

        logger.info(f"Launched: {launch_cmd}")
        return True, f"Launched successfully"

    except FileNotFoundError:
        logger.error(f"Executable not found: {launch_cmd}")
        return False, f"Executable not found: {launch_cmd}"
    except PermissionError:
        logger.error(f"Permission denied: {launch_cmd}")
        return False, f"Permission denied"
    except Exception as e:
        logger.error(f"Failed to launch {launch_cmd}: {e}")
        return False, f"Launch failed: {e}"
