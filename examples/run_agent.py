from ruamel.yaml import YAML
import os
import sys

# Add the project root to the Python path to allow importing from 'src'
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(project_root)

from src.agent import GreeterTool

def main():
    """
    This script demonstrates how to load the agent with custom settings.
    """
    # Path to the configuration file
    config_path = os.path.join(project_root, 'config', 'settings.yaml')

    # Default values in case the config file is missing or incomplete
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

    # Create a tool instance with the loaded settings
    agent = GreeterTool(name=agent_name, greeting_message=agent_greeting)

    # Use the agent to get a greeting
    greeting = agent.greet()
    print(greeting)

if __name__ == "__main__":
    main()
