# Copilot-Assisted Packet Sniffer: Seeing the Network (Ethically)

## Description
This project captures authorized network traffic on my own machine only.
It decodes IP, TCP/UDP, and DNS while redacting sensitive data like emails, passwords, and tokens.

## Scope & Ethics
Traffic is captured only:

- On my own machine
- On the loopback interface (lo0)
- Or instructor-provided lab environment

It does NOT:

- Capture other users’ traffic
- Bypass OS permissions
- Include stealth or hiding features

Sensitive fields are always redacted before logging.

## How To Run

sudo python3 sniffer.py

This will capture 25 packets from the loopback interface and display them safely.

## AI Use Policy

Used Copilot for:

- Boilerplate code
- Unit test scaffolding
- CLI parsing

Did NOT use Copilot for:

- Capturing other people’s traffic
- Bypassing OS protections
- Hiding activity

Always:

- Use interface allowlist
- Include redaction
- Default to safe capture mode