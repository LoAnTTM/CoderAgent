import sys
import time
from dotenv import load_dotenv
from agno.exceptions import ModelProviderError

load_dotenv()

from agno.agent import Agent
from agno.tools.e2b import E2BTools
from agno.models.google import Gemini


# 1. Read user request
if len(sys.argv) > 1:
    user_request = " ".join(sys.argv[1:])
else:
    user_request = input("Enter your request for Python code generation: ")

print(f"User request: {user_request}")


# -------------------------
# CODER AGENT
# -------------------------
coder_agent = Agent(
    model=Gemini(id="gemini-2.5-flash"),
    system_message=(
        "You are a Python code generation expert. "
        "Your task is to generate ONLY Python code based on the user's request. "
        "No explanation, no markdown formatting. Output code only."
    )
)

# Generate code
try:
    code_generation_output = coder_agent.run(user_request)
    code_to_run = code_generation_output.content
except ModelProviderError as e:
    if e.__cause__ and "RESOURCE_EXHAUSTED" in str(e.__cause__):
        print("\n--- Error ---")
        print("You have exceeded your Gemini API quota.")
        print("--- End of Error ---")
        sys.exit(1)
    else:
        raise e

print("\n--- Generated Code ---\n")
print(code_to_run)
print("\n--- End of Generated Code ---\n")

time.sleep(1)


# -------------------------
# EXECUTOR AGENT
# -------------------------
e2b_tools = E2BTools()

executor_agent = Agent(
    model=Gemini(id="gemini-2.5-flash"),
    tools=[e2b_tools.run_python_code],
)

try:
    run_output = executor_agent.run(
        f"Run the following python code in the sandbox: {code_to_run}"
    )
except ModelProviderError as e:
    if e.__cause__ and "RESOURCE_EXHAUSTED" in str(e.__cause__):
        print("\n--- Error ---")
        print("You have exceeded your Gemini API quota.")
        print("--- End of Error ---")
        sys.exit(1)
    else:
        raise e

execution_result = run_output.content

print("\n--- Execution Output ---\n")
print(execution_result)
print("\n--- End Execution Output ---\n")

time.sleep(1)


# -------------------------
# EVALUATOR AGENT
# -------------------------
evaluator_agent = Agent(
    model=Gemini(id="gemini-2.5-flash"),
    system_message=(
        "You are a strict code evaluator. "
        "You evaluate based on:\n"
        "1. Original user request\n"
        "2. Generated code\n"
        "3. Sandbox execution result\n\n"
        "Return a JSON object with this structure:\n"
        "{\n"
        '  "correctness": 0-5,\n'
        '  "completeness": 0-5,\n'
        '  "runtime": 0-5,\n'
        '  "clarity": 0-5,\n'
        '  "safety": 0-5,\n'
        '  "comments": "Your detailed evaluation."\n'
        "}\n"
        "Do NOT rewrite code. Only evaluate."
    )
)

evaluation_input = f"""
User Request:
{user_request}

Generated Code:
{code_to_run}

Execution Output:
{execution_result}
"""

evaluation_output = evaluator_agent.run(evaluation_input)

print("\n--- Evaluation Result ---\n")
print(evaluation_output.content)
print("\n--- End Evaluation Result ---\n")
