# Voice-Controlled Robotic Arm Integration

This local showcase repository presents a university-team V2 integration project built on the open-source BCN3D Moveo robotic-arm platform. It is intended as a clean, recruiter-facing snapshot of the work the team supported: assembling and integrating the robotic arm, preparing the Raspberry Pi development environment, experimenting with voice/AI interaction, recording stepper calibration data, and documenting the integration path.

This repository does not claim ownership of the base robot design. The team contribution was integration, adaptation, testing, and documentation around an existing open-source robotic-arm platform.

## Team Integration Scope

- Mechanical assembly and integration of a V2 robotic-arm build based on BCN3D Moveo.
- Raspberry Pi setup for remote access and development workflows.
- Python-based AI chat and voice-interaction experiments.
- Stepper joint calibration/testing data capture for joints J1 through J5.
- Build documentation, demo media organization, and public-release preparation.

## Supported Hardware And Software Stack

The included materials support the following stack only:

- BCN3D Moveo-based robotic arm build.
- Raspberry Pi as a local development/control target.
- Stepper-driven joints documented as J1 through J5.
- Python AI interaction scripts in `team-v2/ai/`.
- OpenAI-compatible API usage through the Python `openai` client.
- Local environment-variable loading with `python-dotenv`.
- Local microphone/audio capture and playback dependencies used by the voice prototype.
- Tailscale, VS Code Remote SSH, and optional VNC-style access for Raspberry Pi development.

AI features require the user's own API credentials, a local environment file that is not committed, compatible audio hardware, and access to the relevant local robotic-arm hardware. The scripts are preserved as team prototype artifacts and should be reviewed before public release or reuse.

## Repository Layout

```text
README.md
ATTRIBUTION.md
docs/
  raspberry-pi-integration.md
  calibration-testing.md
  design-files-inventory.md
  demo-notes.md
licenses/
  BCN3D-Moveo-MIT-LICENSE.txt
  UPSTREAM_LICENSE_PENDING.md
team-v2/
  ai/
    ai_chat.py
    ai_voice_chat.py
    requirements.txt
media/
  photos/
```

## Calibration And Testing Notes

The workbook-derived notes in `docs/calibration-testing.md` summarize recorded joint step counts, measured angles, timing, measured lengths, and spreadsheet limit rows for J1 through J5. The spreadsheet supports calibration context only; it does not by itself establish final accuracy, repeatability, payload capability, or safety limits.

## Attribution And Release Status

This project is based on the open-source BCN3D Moveo robotic-arm platform. The preserved upstream MIT license is included at `licenses/BCN3D-Moveo-MIT-LICENSE.txt`. The team contribution represented here is integration, adaptation, testing, and documentation around the platform, not ownership of the base robot design.

No STL, CAD, firmware, BOM, or video files are included in this showcase snapshot yet.
