# Chatbot - CLI

This Python script allows users to interact with the OpenAI Chat API. It handles client setup, model selection, system prompt configuration, and a continuous chat session until the user types `exit`.

---

## Features

* **API Client Setup**: Automatically loads environment variables (e.g., `OPENAI_API_KEY`) using `dotenv` and initializes the `OpenAI` client.
* **Model Selection**: Prompts the user to select one of the following available models, defaulting to `gpt-4o-mini`
* **System Prompt Configuration**: Allows the user to define a custom system prompt to guide the model's behavior, with a default "joker" persona.
* **Interactive Chat**: Runs a continuous loop for user input, maintaining the chat history for context in subsequent API calls.

---

## Prerequisites

1.  **Python 3.x**
2.  **Required Libraries**:
    ```bash
    pip install openai python-dotenv
    ```
3.  **API Key**: An OpenAI API key must be set in a file named `.env` in the same directory as the script:
    ```
    # .env
    OPENAI_API_KEY="YOUR_API_KEY_HERE" 
    ```

---

## Run the code

1.  Ensure you have completed the prerequisites above.
2.  Run the script from your terminal:

    ```bash
    python main.py
    ```

3.  Follow the on-screen prompts to select a model and set the system prompt.
4.  Start chatting! Type `exit` at any time to end the session.