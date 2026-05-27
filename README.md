# NotebookLM Clone

A Python-based tool that uses Google's Gemini API to process large text files (books, documents) through multiple parallel prompts, acting as a personal AI research assistant similar to Google's NotebookLM.

## Features

- **Parallel Processing**: Uses `asyncio` to send multiple prompt-based analysis tasks to the Gemini API concurrently.
- **Context-Aware**: Allows providing global context alongside the specific prompts and source material.
- **Easy Configuration**: Configurable via `.env` files for secure API key management.

## Prerequisites

- Python 3.8+
- A Google Gemini API key

## Installation

1. Clone or download the repository.
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set up your environment variables:
   Copy the `.env.example` file to a new file named `.env` and add your Gemini API key.
   ```bash
   cp .env.example .env
   ```
   Edit `.env`:
   ```
   GEMINI_API_KEY=your_actual_api_key_here
   GEMINI_MODEL_NAME=gemini-1.5-pro
   ```

## Project Structure

- `src/`: Contains the core logic.
  - `api_client.py`: The asynchronous Gemini API client handling parallel requests.
- `prompts/`: Directory to store your custom prompt templates.
- `requirements.txt`: Python dependencies.
- `.env.example`: Template for environment variables.

## Usage

This tool is designed to read source materials (like text files) and apply multiple prompts to them to extract insights, summaries, or structured data.

*Note: The main entry point script (e.g., `main.py`) to wire up reading from the `prompts` directory and the source text files should be configured according to your specific workflow.*

## Dependencies

- `google-generativeai`: Official Google Generative AI SDK.
- `python-dotenv`: For loading environment variables from `.env`.
- `aiohttp`: Asynchronous HTTP client (used under the hood).
- `tqdm`: Fast, extensible progress bar.
