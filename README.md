# NEDI - Personal Desktop Assistant

A local-first, EDI-inspired personal assistant for Windows that controls desktop applications, learns your command patterns, and responds with personality.

## Features

- **Desktop Control** - Open, focus, and close applications via natural commands
- **Learning System** - Maps your phrases to commands over time (no model training required)
- **Personality** - Configurable tone and responses while keeping execution strict
- **Local-First** - Core functionality works offline; your hardware, your data
- **Extensible** - Add new apps and actions easily via YAML config

## Quick Start

```bash
# Clone and setup
cd nedi
python -m venv .venv
.venv\Scripts\activate
pip install -e .

# Run
python -m nedi.main
```

## Usage

```
NEDI online. Type a command.
> open brave
Acknowledged. Opened brave.

> focus terminal
Done. Focused terminal.

> close notepad
Completed. Closed notepad.
```

## Configuration

### Adding Apps
Edit `nedi/config/apps.yaml`:
```yaml
apps:
  myapp:
    aliases: ["myapp", "my application", "app"]
    launch: "C:\\Path\\To\\app.exe"
```

### Personality
Edit `nedi/config/persona.yaml` to customize NEDI's tone and catchphrases.

## Roadmap

- [x] Text CLI with open/focus/close
- [ ] Confirmation system for destructive actions
- [ ] Synonym learning and persistence
- [ ] Voice interface (push-to-talk)
- [ ] Wake word activation
- [ ] Multi-monitor window management

## Hardware

Designed to run on local hardware. Tested with:
- RTX 4090 / RTX 5000
- For voice features: GPU-accelerated STT/TTS

## License

Private project.
