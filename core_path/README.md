# Core Path: build Sara's shop assistant in 10 steps

Each `step_XX` folder is a complete, working copy of the code at the end of that step.
Stuck? Compare your files with the folder for your step, or run it from there.

| Step | Folder | Run it | What it can do after this step |
|---|---|---|---|
| 0 | step_00 | `uv run hello.py` | Checks your setup and says which model you're using |
| 1 | step_01 | `uv run assistant.py` | Talks in Sara's voice in the terminal |
| 2 | step_02 | `uv run assistant.py` | Answers from Sara's FAQ, and only from it |
| 3 | step_03 | `uv run app.py` | Chats in a window in your browser |
| 4 | step_04 | `uv run app.py` | Looks up an order (its first tool) |
| 5 | step_05 | `uv run app.py` | Uses several tools by itself (the agent loop) |
| 6 | step_06 | `uv run app.py` | Opens tickets and hands customers to Sara |
| 7 | step_07 | `uv run tests.py` | Passes tests with 5 difficult customers |
| 8 | step_08 | `uv run app.py`, `uv run approve.py` | Stops off-topic messages; Sara approves every refund |
| 9 | step_09 | `uv run app.py` | Gets its tools from Sara's MCP server |
| 10 | step_10 | `uv run app.py` | Runs online with a public link |

Run each command inside its step folder, for example `cd core_path/step_05` then `uv run app.py`.

## Free or paid: you choose, and you can switch any time

You never edit code to switch. `llm.py` reads the `.env` file in the project folder.

### Option A: free (no key)
1. Install Ollama from ollama.com.
2. In a terminal: `ollama pull qwen3:4b` (about 2.5 GB; 16 GB RAM recommended).
3. In `.env`, set `USE_FREE=yes` (or leave both keys empty).
4. `cd core_path/step_00` and `uv run hello.py`. It prints `Using Ollama (free): qwen3:4b`.

### Option B: paid (better and faster answers)
1. Get a key: OpenAI (platform.openai.com) or Anthropic (console.anthropic.com). A few dollars is plenty: a whole Core Path run costs well under a dollar with the small models.
2. Paste it in `.env`: `OPENAI_API_KEY=...` or `ANTHROPIC_API_KEY=...`
3. Remove `yes` from `USE_FREE=` (leave it empty).
4. `uv run hello.py` again. It prints `Using OpenAI: gpt-5.4-mini` or `Using Claude: claude-haiku-5-5`.

### See the difference yourself
In step 7, run `uv run tests.py` once with the free model and once with a paid one, and compare the scores.
Our own run (15 Dec 2026): the free model passed 4 of 5 in about 15 minutes on an 8 GB Mac;
OpenAI's gpt-5.4-mini passed 5 of 5 in 19 seconds.

Which one wins if several are set? `USE_FREE=yes` first, then OpenAI, then Claude, then free Ollama.
Want another Ollama model? Add `OLLAMA_MODEL=its-name` to `.env`.
