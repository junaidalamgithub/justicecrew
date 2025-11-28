# Justicecrew Crew

Welcome to the Justicecrew Crew project, powered by [crewAI](https://crewai.com). This template is designed to help you set up a multi-agent AI system with ease, leveraging the powerful and flexible framework provided by crewAI. Our goal is to enable your agents to collaborate effectively on complex tasks, maximizing their collective intelligence and capabilities.

## Installation

Ensure you have Python >=3.10 <3.14 installed on your system. This project uses [UV](https://docs.astral.sh/uv/) for dependency management and package handling, offering a seamless setup and execution experience.

First, if you haven't already, install uv:

```bash
pip install uv
```

Next, navigate to your project directory and install the dependencies:

(Optional) Lock the dependencies and install them by using the CLI command:
```bash
crewai install
```
### Customizing

**Add your `GEMINI_API_KEY` into the `.env` file**


## Running the Project

To kickstart your crew of AI agents and begin task execution, run this from the root folder of your project:

```bash
$ crewai run
```

This command initializes the justicecrew Crew, assembling the agents and assigning them tasks as defined in your configuration.

This example, unmodified, will run the create a `report.md` file with the output of a research on LLMs in the root folder.

## Understanding Your Crew

The justicecrew Crew is composed of multiple AI agents, each with unique roles, goals, and tools. These agents collaborate on a series of tasks, defined in `config/tasks.yaml`, leveraging their collective skills to achieve complex objectives. The `config/agents.yaml` file outlines the capabilities and configurations of each agent in your crew.

# JusticeCrew ⚖️

A fun and educational **crewAI** demo that simulates a criminal court trial for a murder case using three specialized AI agents:

- **Prosecutor Agent** – Builds the case against the accused  
- **Defense Lawyer Agent** – Defends the accused and pokes holes in the prosecution’s arguments  
- **Judge Agent** – Evaluates both sides, asks clarifying questions, and delivers a final verdict  

This repository was generated with the official `crewai` CLI and serves as a complete, ready-to-run example of hierarchical and sequential agent collaboration in crewAI.

**Purely a demonstration / educational project** – no real legal value!

## Demo Video

Watch the full walkthrough and live demo on YouTube:  
https://www.youtube.com/watch?v=YOUR_VIDEO_ID_HERE

*(Replace the link above with your actual tutorial video once uploaded)*

## Tech Stack

- **Framework**: crewAI (latest)
- **LLM Backend**: Google Gemini (`gemini-1.5-flash` by default) – easily swap to OpenAI, Anthropic, Grok, Ollama, etc.
- **Package / Virtual Environment Manager**: [uv](https://docs.astral.sh/uv/) (ultra-fast Python package manager)
- **Python**: ≥3.10 recommended

## Quick Start

```bash
# 1. Clone the repo
git clone https://github.com/yourusername/justicecrew.git
cd justicecrew

# 2. Install dependencies with uv (creates .venv automatically)
uv sync --all-extras

# 3. Copy the example env file and add your API key
cp .env.example .env
# Edit .env and add your Gemini API key (or any other provider)
# Example for Gemini:
# GOOGLE_API_KEY=your_gemini_api_key_here

# 4. Run the trial!
uv run crewai run
