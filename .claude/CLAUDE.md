# NEDI Project Context

## What is NEDI?

NEDI is a local-first personal desktop assistant for Windows, inspired by Jarvis (Iron Man) and EDI (Mass Effect). The goal is a powerful, personalized agent that:
- Controls the user's desktop (open/focus/close apps, window management)
- Learns the user's command patterns over time
- Has a distinct personality (dry, helpful, slightly snarky)
- Runs entirely on local hardware (RTX 4090 + RTX 5000 available)
- Evolves into voice-controlled assistant with wake word

## Owner/User Context

- **Platform**: Windows (primary dev environment, despite preferring Linux)
- **Hardware**: RTX 4090 + RTX 5000 - more than enough for local LLM + STT + TTS
- **Target apps (v1)**: Notepad, File Explorer, Task Manager, Terminal, Brave
- **Voice goal**: EDI-like robotic voice (NOT cloned from Mass Effect - copyright)
- **Philosophy**: Start simple, iterate, make it "learn" the user over time

---

## Architecture

```
nedi/
├── README.md
├── pyproject.toml
├── .gitignore
├── .claude/
│   ├── CLAUDE.md          # This file - full project context
│   ├── TODO.md            # Living task list
│   ├── settings.json      # Claude Code permissions
│   └── commands/          # Slash commands
├── nedi/
│   ├── __init__.py
│   ├── main.py            # CLI entrypoint
│   ├── config/
│   │   ├── apps.yaml      # App definitions + aliases
│   │   ├── persona.yaml   # Personality config
│   │   └── policy.yaml    # Safety rules, confirmations
│   ├── nlu/
│   │   └── parse.py       # Text → intent parsing
│   ├── actions/
│   │   ├── open_app.py
│   │   ├── focus_app.py
│   │   ├── close_app.py
│   │   └── windows.py     # pywinauto helpers
│   ├── memory/
│   │   └── synonyms.json  # Learned user phrases
│   └── logs/
│       └── actions.log    # Audit trail
```

---

## Tech Stack (Do Not Reinvent)

### Core Dependencies
| Purpose | Library | Why |
|---------|---------|-----|
| Windows UI automation | **pywinauto** | Production-ready, better than AHK for Python |
| Process management | **psutil** | Cross-platform, reliable |
| Fuzzy matching | **rapidfuzz** | Fast, handles typos and aliases |
| Config | **pyyaml** | Simple, human-readable |
| CLI (later) | **typer** or **click** | If we need subcommands |

### Future Voice Stack
| Purpose | Tool | Notes |
|---------|------|-------|
| Wake word | **openWakeWord** | Open source, local |
| Speech-to-text | **whisper.cpp** | GPU-accelerated, fast |
| Text-to-speech | **Piper** (or maintained fork) | Local, customizable |
| Voice pipeline | **Wyoming protocol** | If integrating Home Assistant |

### Agent Frameworks (Reference, Not Required for v1)
- **LangGraph** - If we need complex workflows later
- **OpenAI Agents SDK** - Simple tool calling reference
- **MCP (Model Context Protocol)** - Future integration standard

### Existing Tools to Learn From
- **Home Assistant** - Smart home + automation patterns
- **Mycroft** - Voice assistant architecture
- **AutoGPT/BabyAGI** - Task decomposition patterns

---

## Design Principles

### 1. Safety First
- **Confirmation tiers**: Safe actions run immediately, destructive actions require confirmation
- **Allowlist approach**: Only control apps explicitly configured
- **Audit logging**: Every action logged with timestamp
- **No arbitrary shell execution**: Actions are predefined, not generated

### 2. Personality Separate from Execution
- NEDI can be witty, snarky, have catchphrases
- But action logic is strict and deterministic
- Personality never overrides safety checks

### 3. Learn via Synonyms, Not Model Training
- User says unknown phrase → NEDI asks once → saves mapping
- Embeddings + fuzzy search over command catalog
- No expensive fine-tuning required
- Feels like "training" but is just pattern storage

### 4. Local-First, Cloud-Optional
- Core commands work without internet
- LLM is enhancement for ambiguous queries, not requirement
- User's hardware, user's data

### 5. Start Simple, Scale Up
- Text CLI first (fast to ship, easy to test)
- Add voice later (push-to-talk → wake word)
- Add LLM reasoning only when needed

---

## Security Guidelines

### Must Do
- [ ] Validate all app paths before execution
- [ ] Sanitize user input before passing to subprocess
- [ ] Log every action with timestamp and input
- [ ] Require confirmation for: close all, kill process, system commands
- [ ] Never store credentials in config files
- [ ] Keep synonyms.json out of git (may contain personal patterns)

### Must Not Do
- [ ] Never execute arbitrary shell commands from user input
- [ ] Never run with elevated privileges unless explicitly needed
- [ ] Never auto-update without user consent
- [ ] Never send data to cloud without explicit opt-in

### Confirmation Tiers
```
SAFE (no confirm):     open app, focus app, volume up/down
CAREFUL (soft confirm): close app, minimize all
DANGEROUS (hard confirm): kill process, close all windows, system shutdown
```

---

## Development Workflow

### Setup
```bash
cd C:\Users\mj\nedi
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
```

### Running
```bash
python -m nedi.main
```

### Testing
```bash
pytest tests/
```

### Adding Features
1. Check TODO.md for current priorities
2. Create feature branch if using git
3. Add tests for new functionality
4. Update this file if architecture changes
5. Update TODO.md when complete

---

## Implementation Details

### Intent Parsing (nlu/parse.py)
```python
# Pattern: <intent> <target>
# Intents: open, focus, close, (later: minimize, maximize, move, volume, etc.)
# Uses regex for speed, falls back to fuzzy match for unknown phrases
```

### App Resolution
```python
# 1. Exact alias match
# 2. Fuzzy match (rapidfuzz, threshold 75%)
# 3. If no match: ask user to map it, save to synonyms.json
```

### Window Finding (actions/windows.py)
```python
# Uses pywinauto Desktop(backend="uia")
# Searches by window title contains (case-insensitive)
# Returns first match - TODO: handle multiple windows
```

### Personality (config/persona.yaml)
```yaml
name: "NEDI"
style:
  tone: "dry, helpful, slightly snarky but friendly"
  verbosity: "short"
catchphrases:
  confirm: ["Acknowledged.", "Understood.", "As you wish."]
  done: ["Completed.", "Done.", "Task finished."]
  unsure: ["Clarify your intent.", "I need more information."]
```

---

## Known Gaps / Future Work

### Ambiguity Handling
- Multiple windows matching same app (e.g., two Terminal windows)
- Need "show candidates" or "which one?" flow

### Multi-Monitor
- Window positioning across monitors
- "Move to monitor 2" commands

### Voice Latency Targets
- Wake → transcript start: instant
- End of speech → transcript: 200-600ms
- Transcript → action: 50-200ms
- Total round-trip: under 1 second

### Streaming
- Stream partial STT for faster perceived response
- Start TTS before full response generated

---

## Recovery Instructions

If all context is lost, here's how to continue:

1. **Read this file** - Contains full project context
2. **Check TODO.md** - Current task list and priorities
3. **Review existing code** - `nedi/` directory has implementation
4. **Run the app** - `python -m nedi.main` to see current state
5. **Check logs** - `nedi/logs/actions.log` for recent activity

The user wants a Jarvis-like assistant. Start simple (text commands), make it reliable, add personality, then voice. Don't over-engineer.
