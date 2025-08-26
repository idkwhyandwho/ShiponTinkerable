from ruamel.yaml import YAML
import os
import sys

# Add the project root to the Python path to allow importing from 'src'
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(project_root)

from src.agent import GreeterTool
from google.adk.agents.llm_agent import LlmAgent

def main():
    """
    This script demonstrates how to load and run the agent using the ADK.
    """
    # Path to the configuration file
    config_path = os.path.join(project_root, 'config', 'settings.yaml')

    # Default values
    agent_name = "DefaultAgent"
    agent_greeting = "Hello!"

    # Load configuration from YAML file
    if os.path.exists(config_path):
        yaml = YAML(typ='safe')
        with open(config_path, 'r') as f:
            config = yaml.load(f)
            if config and 'agent' in config:
                agent_config = config['agent']
                agent_name = agent_config.get('name', agent_name)
                agent_greeting = agent_config.get('greeting_message', agent_greeting)

    # Create an instance of our custom tool
    greeter_tool = GreeterTool(name=agent_name, greeting_message=agent_greeting)

    # Create an LLM-based agent and equip it with the greeter tool
    # Note: This requires a configured LLM, which might need API keys.
    # For now, we will just demonstrate the tool usage directly.
    # In a real scenario, you would configure a model like this:
    # from adk.models import Gemini
    # agent = LlmAgent(model=Gemini())

    # Since we don't have a configured LLM, we can't run a full agent workflow.
    # Instead, we will demonstrate that the tool itself works as expected.
    # This is a temporary measure for this step.

    # For now, let's just call the tool directly to show it works.
    print("Directly calling the tool's greet() method:")
    print(greeter_tool.greet())

if __name__ == "__main__":
    main()
