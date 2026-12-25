<a href="https://hamad.no/en/">
  <picture>
    <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/hero-dark-narrow.svg">
    <source media="(max-width: 600px)" srcset="assets/hero-light-narrow.svg">
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
    <img src="assets/hero-light.svg" width="100%" alt="Hammad Mir. IT consultant working with Microsoft 365, security, PowerShell and local AI.">
  </picture>
</a>

I run, secure and automate Microsoft 365 and Windows environments as an IT consultant at **Sagene Data AS** in Oslo. In my own time I build local AI systems that can act on a computer without being given free rein.

**[hamad.no](https://hamad.no/en/)** · [Projects](#projects) · [What I work with](#what-i-work-with) · [Background](#background)

## Projects

### Raven Core

A local AI agent for Windows. The language model works out what you mean, and Rust decides what is allowed to happen.

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/raven-dark-narrow.svg">
  <source media="(max-width: 600px)" srcset="assets/raven-light-narrow.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/raven-dark.svg">
  <img src="assets/raven-light.svg" width="100%" alt="Six stages: understand, ground, authorize, execute, verify and audit. An allowed request passes all six. A denied request stops at authorize, nothing runs, and the refusal is logged.">
</picture>

The model can only suggest one bounded action. Rust checks it against the real state of the system, applies the policy, runs it, and looks at the result before Raven says it worked. If anything is unknown or unclear, the action stops.

In active development, with private source code. [Read how it is built](https://hamad.no/en/case-studies/raven-core)

`Rust` `Local LLMs` `Windows` `Security`

### IT Support System Scanner

Checks a Windows PC, puts the problems first, and makes a report that can be shared without computer names, user names and addresses.

<a href="https://github.com/soldercore/IT-Support-System-Scanner">
  <img src="https://raw.githubusercontent.com/soldercore/IT-Support-System-Scanner/main/docs/scan.gif" width="100%" alt="The scanner ticks off each part of the PC, then shows a health score and a list of problems with suggested next steps.">
</a>

It reads the system and changes nothing. [See the code and try it](https://github.com/soldercore/IT-Support-System-Scanner)

`PowerShell` `Windows` `Diagnostics`

### Whisplay / GLaDOS

A voice assistant that runs locally on a Raspberry Pi 5. It builds on [PiSugar's open-source Whisplay projects](https://github.com/PiSugar/whisplay-ai-chatbot), which I have adapted to my own setup.

Two of my changes are merged into the original project: [speech from Piper over HTTP](https://github.com/PiSugar/whisplay-ai-chatbot/pull/86) and [streamed answers and tool history from Ollama](https://github.com/PiSugar/whisplay-ai-chatbot/pull/87). [Read about the build](https://hamad.no/en/case-studies/whisplay-glados)

`Raspberry Pi 5` `Ollama` `Faster-Whisper` `Piper`

### Bli Enig

Clear written agreements between private individuals: write it, both sign, and both get a PDF. The idea and concept are mine, and another developer built the site. It is a live prototype. [Open blienig.no](https://blienig.no)

### Privacy guide

Six practical steps towards less tracking, written for people without a technical background. [Read the guide](https://hamad.no/en/personvernguide)

## What I work with

| Area | Tools and topics |
| :-- | :-- |
| **Microsoft** | Microsoft 365, Entra ID, Intune, Defender, Windows |
| **Security** | Identity, endpoints, hardening, monitoring, networking, DNS and VPN |
| **Automation** | PowerShell, Python, Bash, Git |
| **Applied AI** | Local models, Ollama, agents, intent routing, machine learning |

**How I build:** reliable before clever, security from the start, and automation that leaves a trace someone can check.

## Background

| When | What |
| :-- | :-- |
| 2023 to now | IT consultant, Sagene Data AS |
| 2025 to 2026 | Applied Machine Learning, Noroff |
| 2021 to 2023 | Network and IT Security, Noroff |

Have a role or a technical question? [Get in touch at hamad.no](https://hamad.no/en/).
