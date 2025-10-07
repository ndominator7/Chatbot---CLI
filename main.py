from openai import OpenAI
import dotenv
import os

def set_llm_client():
    """Sets up the LLM client"""    

    dotenv.load_dotenv()
    client = OpenAI()
    
    return client

def select_model():
    """Promts user to select model"""

    available_models = ["gpt-4o-mini", "gpt-4o", "gpt-5-mini", "gpt-5"]
    default_model = "gpt-4o-mini"

    model_name = input(f"Choose model: {available_models} or default to {default_model}: ").lower()

    if model_name in available_models:
        return model_name

    else:
        print(f"Defaulting to {default_model}")
        return default_model

def get_sysstem_prompt():
    """Sets the system prompt for the model"""
    
    default_system_prompt = "You are a joker, you will make jokes and play with the user."

    user_sys_prompt = input("\nEnter 1-2 line to guide model behaviour (type default otherwise): ")

    if user_sys_prompt.lower() == "default":
        return default_system_prompt
    else: 
        return user_sys_prompt

def initialize_chat(client, chat_model, system_prompt):
    """Initializes the chat"""

    print(f"\n\nInitiating chat with [{chat_model}]")
    print(f"System Prompt: {system_prompt}")
    print("==========================================\n\n")

    chat_history = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

    while True:
    
        current_input = input("User: ")
    
        if current_input.lower() == "exit":
            break
    
        chat_history.append({
            "role": "user",
            "content": current_input
        })

        try:
            
            response = client.chat.completions.create(
                model=chat_model,
                messages=chat_history
            )
        
        except Exception as e:
            print("==========================================")
            print(f"Execution interrupted: {e}")
            break

        assistant_response = response.choices[0].message.content

        chat_history.append({
            "role": "assistant",
            "content": assistant_response
        })

        print(f"Assistant: {assistant_response}\n")


def main():
    """Orchestrator for the script"""

    # set up llm client
    client = set_llm_client()

    # get user input for model name
    chat_model = select_model()

    # get system prompt
    system_prompt = get_sysstem_prompt()

    # start the chat
    initialize_chat(client=client, chat_model=chat_model, system_prompt=system_prompt)

if __name__ == "__main__":

    main()