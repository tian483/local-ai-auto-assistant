# Local AI Auto Assistant

An open-source, self-hosted automation tool for personal AI assistant workflows. It lets individual developers and hobbyists connect multiple LLM backends to a lightweight local message-processing and reply-generation pipeline, running on personal Windows devices.

## Features

- Pluggable LLM backend interface (multiple providers supported)
- Local message parsing and reply generation for personal automation workflows
- Configurable prompt templates and workflow rules
- No cloud service required; runs entirely on your own machine
- Free for personal and community use

## Why this project

There is a gap between heavyweight commercial automation platforms and the simple, customizable local workflows that self-hosting enthusiasts need. This project provides a minimal, easy-to-read foundation for building personal AI assistant automations, and it welcomes community feedback and contributions.

## Target users

- Individual developers and hobbyists
- Self-hosting users running local AI workflows on personal devices
- Community members who want to customize their own automation rules

## Getting started

```bash
pip install -r requirements.txt
python src/main.py
```

Configure your preferred LLM backend in `config.yaml`.

## License

Released under the [MIT License](./LICENSE).
