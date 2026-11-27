# Week 12 · From an LLM API to an Agent

| Student | ID | Class |
| --- | --- | --- |
| Juliana Lidya (林小蓮) | 111210552 | 資工四 |

## What this project shows

This Python project compares a plain LLM request with a small agent that helps a student plan a study session. In basic mode, the application sends a prompt and displays the model's text. In agent mode, the model can ask Python to calculate how many study blocks fit in the available time. The application runs the function, gives the result back to the model, and displays the finished study plan.

| Mode | Example | Flow |
| --- | --- | --- |
| Basic | Explain a Python `for` loop. | Prompt → model → explanation |
| Agent | Divide 95 minutes into 25-minute study blocks. | Prompt → model → function call → result → model → study plan |

## Run the offline examples

Open Command Prompt or a terminal in the `HW12` folder. The program uses the Python 3 standard library and requires no package installation. If Windows recognizes `py` instead of `python`, use `py` in the commands below.

```text
python main.py basic
python main.py agent
```

The offline mode uses scripted model responses and runs the same Python tool as the live mode. It works without an internet connection or an API key. The agent example prints the requested function and its result.

```text
Mode: Offline demo (scripted model)
Prompt: I have 95 minutes to study Python. Split it into 25-minute blocks and suggest how to use any time left over.
Tool requested: split_study_time({"total_minutes": 95, "block_minutes": 25})
Tool result: {"full_blocks": 3, "leftover_minutes": 20}
Answer: Use 3 full 25-minute blocks for loops, functions, and practice problems. Use the remaining 20 minutes to review mistakes.
```

## Try the live API

Live mode requires an OpenAI API key with access to the selected model and may incur API usage charges. In Windows Command Prompt, set the key for the current terminal session and run either example.

```bat
set "OPENAI_API_KEY=your_api_key_here"
python main.py basic --live
python main.py agent --live
```

In PowerShell, use `$env:OPENAI_API_KEY = "your_api_key_here"` to set the key. Keep the key out of source files, screenshots, and GitHub. The default model is `gpt-5-mini`. Set the `OPENAI_MODEL` environment variable if you use a different Responses API model that supports function calling.

You can also try your own prompt in live mode.

```text
python main.py agent --live --prompt "Plan a 70-minute Python study session in 20-minute blocks."
```

<img width="2382" height="842" alt="image" src="https://github.com/user-attachments/assets/219a5d66-e8bc-4d05-99fd-2e07072984e8" />


## How the agent works

1. The program sends the user's goal and a tool definition to the Responses API. The definition tells the model the tool's name, purpose, and required arguments.
2. The model can return a function call with JSON arguments. Python checks those arguments and runs `split_study_time`. For 95 minutes and 25-minute blocks, `divmod(95, 25)` gives three full blocks and 20 minutes left over.
3. The program returns the result as a `function_call_output` with the original `call_id`. The `previous_response_id` connects that request to the preceding response.
4. The model can request another tool call or write the final plan. The application stops when it receives a text answer or reaches its limit of four model requests.

## Questions for reviewing the code

**Who runs the Python function?** The model requests a function by name and supplies arguments. The Python application decides which registered function to run and executes it locally.

**Why send the tool result back?** The model needs the calculation before it can explain how to use the full blocks and the remaining minutes.

**What would happen with a zero-minute block?** The Python function raises a validation error. The application returns that error as the tool result so the model can respond to it without dividing by zero.

## References

- [Course issue #20 · Week 12 assignment](https://github.com/ccc115a/_se/issues/20)
- [OpenAI API · Function calling](https://developers.openai.com/api/docs/guides/function-calling)
- [OpenAI API · GPT-5 mini](https://developers.openai.com/api/docs/models/gpt-5-mini)
