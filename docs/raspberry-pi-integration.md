# Raspberry Pi Integration Notes

Source: `RaspberryPi/Connect_Pi.docx`

The source guide documents a remote-development workflow for reaching the Raspberry Pi over a private Tailscale network, then using VS Code Remote SSH for file access and development. It also describes optional graphical access through a VNC viewer.

## Remote Access Workflow

1. Install Tailscale on the developer machine and sign in to a personal or project-authorized tailnet.
2. Confirm that the Raspberry Pi is shared into that tailnet and visible to the developer account.
3. Install Visual Studio Code.
4. Install the Microsoft Remote SSH extension in VS Code.
5. Add an SSH host entry that points to the Raspberry Pi's Tailscale IP address, using port 22.
6. Connect through VS Code Remote SSH and open the project folder on the Pi.
7. For graphical access, use a VNC viewer pointed at the same Tailscale IP address if the Pi is configured to accept VNC sessions.

## Operational Notes

- SSH access depends on the Pi being online, reachable through Tailscale, and configured to allow port 22.
- VNC access depends on the Pi's remote-desktop service and firewall configuration.
- The original setup notes included internal device details and credentials; those are intentionally excluded from this public-facing summary.
- Any published setup guide should replace internal account-sharing steps with the current team access process.
