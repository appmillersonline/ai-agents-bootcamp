# Step 10: put it online

Run `uv run app.py`. Besides the local address, Gradio prints a public link
(https://....gradio.live). Anyone can open it while the app runs on your computer.
It's free and stops when you close the app.

Want it online all the time? Upload this folder to any Python host and add your key
as a secret there (never upload .env). requirements.txt lists what the host installs.
Note: the free Ollama option runs only on your own computer, so an online copy needs
an OpenAI or Claude key.
