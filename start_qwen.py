import os
from qwen_agent.agents import Assistant

# Path to your auth/settings
os.environ['QWEN_AGENT_CONFIG'] = r'C:\Users\sumbul\.qwen\settings.json'

def create_project():
    # Model configuration inside llm_config
    llm_cfg = {
        'model': 'qwen-max',
        'model_server': 'dashscope', 
        # API key automatic pick ho jayegi settings.json se
    }
    
    bot = Assistant(llm=llm_cfg, name='TodoBuilder', system_message='You are a helpful web developer.')
    
    print("--- Qwen is Connecting... ---")
    
    messages = [{'role': 'user', 'content': 'Create a clean Todo App with HTML, CSS and JS. Save it as index.html.'}]
    
    # Run the bot
    for response in bot.run(messages=messages):
        print(response)

if __name__ == "__main__":
    create_project()