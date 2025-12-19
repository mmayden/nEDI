"""Intent parsing for NEDI commands."""

from dataclasses import dataclass
from typing import Optional
import re


@dataclass
class ParsedCommand:
    """Represents a parsed user command."""
    intent: str
    target: Optional[str] = None
    raw_input: str = ""
    confidence: float = 1.0


# Intent patterns: maps regex patterns to intent names
INTENT_PATTERNS = [
    # Open/Launch
    (r"^(?:open|launch|start|run)\s+(.+)$", "open"),
    # Focus/Switch
    (r"^(?:focus|switch(?:\s+to)?|show|bring(?:\s+up)?)\s+(.+)$", "focus"),
    # Close/Quit
    (r"^(?:close|quit|exit|shut)\s+(.+)$", "close"),
    # Help
    (r"^(?:help|\?)$", "help"),
    # List apps
    (r"^(?:list|apps|what can you (?:do|control))$", "list_apps"),
    # Exit NEDI
    (r"^(?:exit|quit|bye|goodbye)$", "exit_nedi"),
]


def _normalize_input(text: str) -> str:
    """Normalize user input for parsing."""
    text = text.strip().lower()
    # Remove "nedi" prefix if present (e.g., "nedi, open brave")
    text = re.sub(r"^nedi[,\s]*", "", text)
    # Remove "please" and "can you"
    text = re.sub(r"^(?:please\s+|can you\s+)", "", text)
    # Collapse multiple spaces
    text = re.sub(r"\s+", " ", text)
    return text


def parse(text: str) -> ParsedCommand:
    """
    Parse user input into a structured command.

    Args:
        text: Raw user input

    Returns:
        ParsedCommand with intent and optional target
    """
    raw = text
    normalized = _normalize_input(text)

    if not normalized:
        return ParsedCommand(intent="empty", raw_input=raw)

    # Try each pattern
    for pattern, intent in INTENT_PATTERNS:
        match = re.match(pattern, normalized)
        if match:
            # Extract target if captured
            target = match.group(1).strip() if match.lastindex else None
            return ParsedCommand(
                intent=intent,
                target=target,
                raw_input=raw,
                confidence=1.0
            )

    # No pattern matched - unknown command
    return ParsedCommand(
        intent="unknown",
        target=normalized,
        raw_input=raw,
        confidence=0.0
    )
