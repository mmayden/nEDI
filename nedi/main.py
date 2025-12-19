"""NEDI - Main CLI entrypoint."""

import logging
import random
import sys
from datetime import datetime
from pathlib import Path
from typing import Optional

import yaml
from rapidfuzz import process, fuzz

from nedi.nlu import parse, ParsedCommand
from nedi.actions import open_app, focus_app, close_app


# Setup logging
def setup_logging(log_dir: Path) -> None:
    """Configure logging to file and console."""
    log_dir.mkdir(parents=True, exist_ok=True)
    log_file = log_dir / "actions.log"

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        handlers=[
            logging.FileHandler(log_file, encoding="utf-8"),
            logging.StreamHandler(sys.stdout) if "--debug" in sys.argv else logging.NullHandler(),
        ],
    )


logger = logging.getLogger(__name__)


class NEDI:
    """Main NEDI assistant class."""

    def __init__(self, config_dir: Optional[Path] = None):
        """Initialize NEDI with config."""
        if config_dir is None:
            # Find config relative to this file
            config_dir = Path(__file__).parent / "config"

        self.config_dir = config_dir
        self.apps = self._load_yaml("apps.yaml")
        self.persona = self._load_yaml("persona.yaml")
        self.policy = self._load_yaml("policy.yaml")

        # Build alias lookup
        self._build_alias_map()

    def _load_yaml(self, filename: str) -> dict:
        """Load a YAML config file."""
        path = self.config_dir / filename
        if not path.exists():
            logger.warning(f"Config file not found: {path}")
            return {}
        with open(path, "r", encoding="utf-8") as f:
            return yaml.safe_load(f) or {}

    def _build_alias_map(self) -> None:
        """Build mapping from aliases to app keys."""
        self.alias_map = {}
        apps_dict = self.apps.get("apps", {})
        for app_key, app_info in apps_dict.items():
            # Map the key itself
            self.alias_map[app_key.lower()] = app_key
            # Map all aliases
            for alias in app_info.get("aliases", []):
                self.alias_map[alias.lower()] = app_key

    def say(self, category: str, extra: str = "") -> str:
        """Get a response phrase from persona config."""
        catchphrases = self.persona.get("catchphrases", {})
        phrases = catchphrases.get(category, ["OK."])
        phrase = random.choice(phrases) if phrases else "OK."
        return f"{phrase} {extra}".strip() if extra else phrase

    def resolve_app(self, target: str) -> Optional[str]:
        """
        Resolve user input to an app key.

        Uses exact match first, then fuzzy matching.
        """
        target_lower = target.lower()

        # Exact match
        if target_lower in self.alias_map:
            return self.alias_map[target_lower]

        # Fuzzy match
        choices = list(self.alias_map.keys())
        if not choices:
            return None

        match = process.extractOne(target_lower, choices, scorer=fuzz.WRatio)
        if match and match[1] >= 75:
            return self.alias_map[match[0]]

        return None

    def get_app_info(self, app_key: str) -> Optional[dict]:
        """Get app configuration by key."""
        return self.apps.get("apps", {}).get(app_key)

    def handle_command(self, cmd: ParsedCommand) -> str:
        """
        Execute a parsed command and return response.

        Args:
            cmd: Parsed command from NLU

        Returns:
            Response string to display
        """
        intent = cmd.intent
        target = cmd.target

        # Log the command
        logger.info(f"Command: intent={intent}, target={target}")

        # Handle meta commands
        if intent == "empty":
            return ""

        if intent == "exit_nedi":
            return self.say("farewell")

        if intent == "help":
            return self._help_text()

        if intent == "list_apps":
            return self._list_apps()

        if intent == "unknown":
            return self.say("unsure", f"Try: open/focus/close <app>")

        # Resolve target to app
        if not target:
            return self.say("unsure", "Specify an app.")

        app_key = self.resolve_app(target)
        if not app_key:
            return self.say("unsure", f"Unknown app: '{target}'")

        app_info = self.get_app_info(app_key)
        if not app_info:
            return self.say("error", f"App config missing for: {app_key}")

        # Execute action
        if intent == "open":
            launch_cmd = app_info.get("launch", "")
            if not launch_cmd:
                return self.say("error", f"No launch command for {app_key}")
            success, msg = open_app(launch_cmd)
            return self.say("done" if success else "error", f"{app_key}. {msg}")

        elif intent == "focus":
            title_hint = app_info.get("window_title_contains", app_key)
            success, msg = focus_app(title_hint)
            return self.say("done" if success else "error", msg)

        elif intent == "close":
            title_hint = app_info.get("window_title_contains", app_key)
            success, msg = close_app(title_hint)
            return self.say("done" if success else "error", msg)

        return self.say("unsure", f"Unknown intent: {intent}")

    def _help_text(self) -> str:
        """Return help text."""
        return """Commands:
  open <app>   - Launch an application
  focus <app>  - Bring app to front
  close <app>  - Close app window
  list         - Show available apps
  help         - Show this help
  exit         - Quit NEDI"""

    def _list_apps(self) -> str:
        """List configured apps."""
        apps_dict = self.apps.get("apps", {})
        if not apps_dict:
            return "No apps configured."

        lines = ["Available apps:"]
        for key, info in apps_dict.items():
            aliases = info.get("aliases", [])
            alias_str = ", ".join(aliases[:3])
            lines.append(f"  {key}: {alias_str}")
        return "\n".join(lines)

    def run(self) -> None:
        """Main CLI loop."""
        print(self.say("greeting"))

        while True:
            try:
                text = input("> ").strip()
            except (EOFError, KeyboardInterrupt):
                print(f"\n{self.say('farewell')}")
                break

            if not text:
                continue

            cmd = parse(text)
            response = self.handle_command(cmd)

            if response:
                print(response)

            # Exit if requested
            if cmd.intent == "exit_nedi":
                break


def main():
    """CLI entrypoint."""
    # Setup logging
    log_dir = Path(__file__).parent / "logs"
    setup_logging(log_dir)

    # Run NEDI
    nedi = NEDI()
    nedi.run()


if __name__ == "__main__":
    main()
