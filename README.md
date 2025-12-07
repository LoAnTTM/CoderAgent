# Code Generation Pipeline with Multi-Agent Architecture

This project provides an automated pipeline that generates Python code from a natural language request, executes that code in a secure sandbox, and evaluates the result using a dedicated evaluator agent. The system is built using a three-agent architecture powered by Gemini models and E2B sandbox execution.

## Overview

This pipeline includes three agents, each with a specific responsibility:

### 1. Coder Agent
- Receives a user request written in natural language and generates valid Python code.
- Output is strictly code only.
- Powered by Gemini 2.5 Flash.

### 2. Executor Agent
- Runs the generated Python code inside an isolated E2B sandbox.
- Prevents unsafe execution on the local machine and captures output or errors.

### 3. Evaluator Agent
- Evaluates the quality of the generated code using the following inputs:
  - original user request
  - generated code
  - execution output
- The evaluator returns a JSON-based score that rates:
  - correctness
  - completeness
  - runtime reliability
  - clarity
  - safety

This creates an end-to-end code generation and validation workflow.

## Features

- Automatic Python code generation from natural language.
- Safe execution in a sandboxed environment.
- Automated evaluation with customizable scoring.
- Error handling for API quota issues.
- Works both interactively and via command-line input.

## Project Structure

```
project/
│
├── main.py              # The full multi-agent pipeline (coder/executor/evaluator)
├── README.md            # Documentation
├── .env                 # API keys for Gemini and E2B
├── .venv/               # Python virtual environment (recommended)
└── requirements.txt     # Python dependencies
```

## Requirements

### 1. Create a virtual environment (recommended):

```bash
python -m venv .venv
```

### 2. Activate the virtual environment:

**On macOS/Linux:**
```bash
source .venv/bin/activate
```

**On Windows:**
```bash
.venv\Scripts\activate
```

### 3. Install dependencies:

```bash
pip install agno python-dotenv
```

Or install from `requirements.txt`:

```bash
pip install -r requirements.txt
```

### 4. Set up environment variables:

You must set:

```
E2B_API_KEY=<your_key>
GOOGLE_API_KEY=<your_key>
```

in your `.env` file.

## Usage

### Run with interactive mode:

```bash
python main.py
```

You will be prompted:

```
Enter your request for Python code generation:
```

Example:

```
Write Python code that prints Fibonacci numbers up to 100.
```

### Run with command-line argument:

```bash
python main.py "write Python code that sorts a list"
```

## Pipeline Flow

**Step 1: Coder Agent**
Converts natural language → Python code

**Step 2: Executor Agent**
Executes code safely → returns stdout or error

**Step 3: Evaluator Agent**
Scores the code using predefined criteria → returns JSON

### Example evaluation output:

```json
{
  "correctness": 5,
  "completeness": 4,
  "runtime": 5,
  "clarity": 4,
  "safety": 5,
  "comments": "The code runs correctly and meets the requirements."
}
```

## Customization

You can modify the evaluator rubric inside `main.py`:

```json
{
  "correctness": 0–5,
  "completeness": 0–5,
  "runtime": 0–5,
  "clarity": 0–5,
  "safety": 0–5,
}
```

You may also add:
- deeper static code analysis
- auto-correction loops
- test-case benchmarks
- logging for model experiments

## Troubleshooting

### API quota error (Gemini)
If quota is exceeded, the script prints a clear message and exits gracefully.

### Sandbox errors
If the generated code has syntax or runtime errors, the executor captures them and sends them to the Evaluator Agent.

## Future Enhancements

- Add auto-repair agent loop (Evaluator → Coder → Executor).
- Add real benchmark tests instead of simple LLM scoring.
- Store evaluation history for performance tracking.
- Support multi-language code generation.

## License

MIT License.
