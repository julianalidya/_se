"""Compare a plain LLM request with a tool-using study planner."""

import argparse
import json
import os
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

ENDPOINT = "https://api.openai.com/v1/responses"
DEFAULT_MODEL = "gpt-5-mini"
MAX_TURNS = 4

BASIC_PROMPT = "Explain a Python for loop in one sentence for a beginner."
AGENT_PROMPT = (
    "I have 95 minutes to study Python. Split it into 25-minute blocks "
    "and suggest how to use any time left over."
)

TOOL = {
    "type": "function",
    "name": "split_study_time",
    "description": "Calculate full study blocks and the minutes left over.",
    "strict": True,
    "parameters": {
        "type": "object",
        "properties": {
            "total_minutes": {"type": "integer"},
            "block_minutes": {"type": "integer"},
        },
        "required": ["total_minutes", "block_minutes"],
        "additionalProperties": False,
    },
}


def split_study_time(total_minutes, block_minutes):
    if type(total_minutes) is not int or type(block_minutes) is not int:
        raise ValueError("Both values must be whole minutes.")
    if total_minutes < 0 or block_minutes <= 0:
        raise ValueError("Total time must be nonnegative and block length positive.")
    blocks, leftover = divmod(total_minutes, block_minutes)
    return {"full_blocks": blocks, "leftover_minutes": leftover}


def request_openai(payload):
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("Set OPENAI_API_KEY before running with --live.")

    request = Request(
        ENDPOINT,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )

    try:
        with urlopen(request, timeout=60) as response:
            return json.load(response)
    except HTTPError as error:
        raise RuntimeError(f"OpenAI API returned HTTP {error.code}.") from error
    except (URLError, TimeoutError) as error:
        raise RuntimeError(f"Could not reach the OpenAI API: {error}") from error


def mock_message(response_id, answer):
    return {
        "id": response_id,
        "status": "completed",
        "output": [{
            "type": "message",
            "content": [{"type": "output_text", "text": answer}],
        }],
    }


def request_demo(payload):
    """Return scripted model responses for the two built-in prompts."""
    if "tools" not in payload:
        return mock_message("demo-basic", "A Python for loop repeats an action for each item in a collection.")

    if "previous_response_id" not in payload:
        return {
            "id": "demo-call",
            "status": "completed",
            "output": [{
                "type": "function_call",
                "name": "split_study_time",
                "arguments": json.dumps({"total_minutes": 95, "block_minutes": 25}),
                "call_id": "demo-study-time",
            }],
        }

    tool_result = payload["input"][0]
    if tool_result["call_id"] != "demo-study-time":
        raise RuntimeError("The tool result did not match the demo call.")
    result = json.loads(tool_result["output"])
    return mock_message(
        "demo-final",
        f'Use {result["full_blocks"]} full 25-minute blocks for loops, '
        f'functions, and practice problems. Use the remaining '
        f'{result["leftover_minutes"]} minutes to review mistakes.',
    )


def completed_output(response):
    if response.get("status") != "completed":
        raise RuntimeError(f'Unexpected response status: {response.get("status")}')
    return response["output"]


def answer_text(output):
    parts = [
        part["text"]
        for item in output if item["type"] == "message"
        for part in item["content"] if part["type"] == "output_text"
    ]
    if not parts:
        raise RuntimeError("The model returned no text answer.")
    return "\n".join(parts)


def ask_llm(request_model, model, prompt):
    response = request_model({"model": model, "input": prompt})
    return answer_text(completed_output(response))


def run_tool(call):
    name = call["name"]
    print(f'Tool requested: {name}({call["arguments"]})')
    try:
        if name != TOOL["name"]:
            raise ValueError(f"Unknown tool: {name}")
        arguments = json.loads(call["arguments"])
        if not isinstance(arguments, dict) or set(arguments) != {
            "total_minutes", "block_minutes"
        }:
            raise ValueError("Expected total_minutes and block_minutes.")
        result = split_study_time(**arguments)
    except ValueError as error:
        result = {"error": str(error)}

    output = json.dumps(result)
    print(f"Tool result: {output}")
    return {"type": "function_call_output", "call_id": call["call_id"], "output": output}


def run_agent(request_model, model, prompt):
    settings = {
        "model": model,
        "instructions": (
            "You are a study planner. Use split_study_time whenever "
            "the user asks how to divide a study period into blocks. "
            "Use the result to write a short study plan."
        ),
        "tools": [TOOL],
        "parallel_tool_calls": False,
    }
    next_request = {"input": prompt}

    for _ in range(MAX_TURNS):
        response = request_model({**settings, **next_request})
        output = completed_output(response)
        calls = [item for item in output if item["type"] == "function_call"]
        if not calls:
            return answer_text(output)

        next_request = {
            "previous_response_id": response["id"],
            "input": [run_tool(call) for call in calls],
        }

    raise RuntimeError(f"The agent did not finish within {MAX_TURNS} model requests.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("basic", "agent"))
    parser.add_argument("--live", action="store_true", help="Use the OpenAI Responses API.")
    parser.add_argument("--prompt", help="Override the example prompt in live mode.")
    args = parser.parse_args()
    if args.prompt is not None and (not args.live or not args.prompt.strip()):
        parser.error("--prompt requires --live and a nonempty prompt.")

    request_model = request_openai if args.live else request_demo
    model = os.environ.get("OPENAI_MODEL", DEFAULT_MODEL)
    default_prompt = BASIC_PROMPT if args.mode == "basic" else AGENT_PROMPT
    prompt = args.prompt if args.prompt is not None else default_prompt

    print("Mode: OpenAI API" if args.live else "Mode: Offline demo (scripted model)")
    print(f"Prompt: {prompt}")
    try:
        run = ask_llm if args.mode == "basic" else run_agent
        answer = run(request_model, model, prompt)
    except (RuntimeError, ValueError) as error:
        parser.exit(1, f"Error: {error}\n")
    print(f"Answer: {answer}")


if __name__ == "__main__":
    main()
