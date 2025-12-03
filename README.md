# Mini SWE-Agent Study

This repository is a study project based on [SWE-agent/mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent), designed to understand how to build and operate an autonomous coding agent.

It contains only the minimal code necessary to run the agent, stripped down from the original repository for educational purposes. The main goal of this project was to experiment with system prompts and observe how they affect the agent's behavior.

## Prerequisites

To run this agent, you need:

1.  **Google Gemini API Key**: This project uses Gemini models. You must have a valid API key.
2.  **uv**: This project uses `uv` for dependency management.

## Installation & Usage

1.  **Install uv** (if not installed):

    ```bash
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```

2.  **Set up the environment variable**:

    ```bash
    export GEMINI_API_KEY="your_api_key_here"
    ```

3.  **Run the agent**:
    ```bash
    uv run main.py
    ```

When you run the script, you will be prompted to choose whether to use a custom configuration (`config/custom.yaml`) and select a language for the agent's responses.

## Disclaimer

This is not the official `mini-swe-agent` repository. It is a personal fork/study project created solely for learning purposes. All credit for the original concept and core logic goes to the [SWE-agent team](https://github.com/SWE-agent).
