# NEDI Development TODO

> Living task list. Update as work progresses.

## Current Phase: v0.1 - Core Text CLI

### In Progress
- [ ] Scaffold core project structure

### Up Next
- [ ] Create pyproject.toml with dependencies
- [ ] Create nedi/config/apps.yaml (5 starter apps)
- [ ] Create nedi/config/persona.yaml
- [ ] Create nedi/config/policy.yaml
- [ ] Implement nedi/nlu/parse.py (intent parsing)
- [ ] Implement nedi/actions/windows.py (pywinauto helpers)
- [ ] Implement nedi/actions/open_app.py
- [ ] Implement nedi/actions/focus_app.py
- [ ] Implement nedi/actions/close_app.py
- [ ] Implement nedi/main.py (CLI loop)
- [ ] Add basic logging to actions.log
- [ ] Test with 5 target apps (notepad, explorer, task manager, terminal, brave)

---

## Phase v0.2 - Safety & Learning

### Confirmations
- [ ] Add confirmation tiers to policy.yaml
- [ ] Implement confirmation prompts in main.py
- [ ] Add "close all" command with hard confirm

### Synonym Learning
- [ ] Create memory/synonyms.json structure
- [ ] Log unknown phrases
- [ ] Prompt user to map unknown → known command
- [ ] Save and load learned synonyms
- [ ] Use synonyms in resolution

### Logging
- [ ] Structured action logging (timestamp, intent, target, result)
- [ ] Log file rotation (don't let it grow forever)

---

## Phase v0.3 - Polish & Personality

### Personality
- [ ] Randomize catchphrases (not always same response)
- [ ] Add context-aware responses ("Brave is already running")
- [ ] Add "mood" or verbosity toggle

### UX Improvements
- [ ] Better error messages
- [ ] Help command
- [ ] List configured apps command
- [ ] History of recent commands

### Multi-Window Handling
- [ ] Detect multiple matching windows
- [ ] "Which one?" prompt with numbered list
- [ ] Remember preference for next time

---

## Phase v0.4 - Voice (Push-to-Talk)

### STT Integration
- [ ] Integrate whisper.cpp or faster-whisper
- [ ] Push-to-talk keybind (e.g., hold Ctrl+Space)
- [ ] VAD for end-of-speech detection

### TTS Integration
- [ ] Integrate Piper or alternative
- [ ] Create robotic voice profile (NEDI-inspired, not cloned)
- [ ] Speak responses after actions

### Pipeline
- [ ] Audio input → STT → parse → action → TTS → audio output
- [ ] Measure and optimize latency

---

## Phase v0.5 - Always-On Voice

### Wake Word
- [ ] Integrate openWakeWord
- [ ] Custom wake word training ("NEDI" or "Hey NEDI")
- [ ] Background listening without high CPU

### Optimizations
- [ ] Keep models hot in memory
- [ ] Background window index (don't scan on every command)
- [ ] Streaming STT for faster response

---

## Future Ideas (Backlog)

### More Actions
- [ ] Volume control (up, down, mute)
- [ ] Mnedia control (play, pause, next)
- [ ] Window management (minimize, maximize, move to monitor)
- [ ] Screenshot capture
- [ ] Clipboard operations

### Integrations
- [ ] Calendar/reminders
- [ ] Weather
- [ ] System stats (CPU, memory, GPU temp)
- [ ] Network status

### LLM Enhancement
- [ ] Local LLM for ambiguous queries
- [ ] Two-model approach (fast router + smart reasoner)
- [ ] Context-aware suggestions

### Phone Control
- [ ] ADB integration for Android
- [ ] Sync notifications
- [ ] Send SMS/calls

---

## Completed

_Move items here when done_

- [x] Create .gitignore
- [x] Create .claude/CLAUDE.md
- [x] Create .claude/commands/
- [x] Create .claude/settings.json
- [x] Create README.md
- [x] Create .claude/TODO.md

---

## Notes

- **Hardware**: RTX 4090 + RTX 5000 available for local inference
- **Priority**: Get text CLI working reliably before voice
- **Philosophy**: Simple first, then iterate
