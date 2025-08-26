# Tinkerable Agent

This project is a starting point for building a "tinkerable" AI agent. The goal is to create a system that is easy to understand, customize, and extend, with a focus on local-first operation and zero-hassle setup.

## Philosophy

The "tinkerable" philosophy means you are in control. You should be able to easily:
- **Customize:** Change the agent's behavior through simple configuration files.
- **Extend:** Add new capabilities to the agent by writing your own Python code.
- **Explore:** Understand how the agent works without digging through complex codebases.

## Project Structure

The project is organized as follows:

- `src/`: Contains the core source code for the agent.
  - `agent.py`: Contains the agent's tools, like the `GreeterTool`.
- `config/`: Contains configuration files.
  - `settings.yaml`: A user-friendly file for customizing the agent's properties.
- `examples/`: Contains example scripts showing how to use the agent.
  - `run_agent.py`: A script to run the agent with the settings from `config/settings.yaml`.
- `requirements.txt`: Lists the Python dependencies for this project.

## Getting Started

### Prerequisites

- Python 3.6+

### Installation

1.  Clone this repository:
    ```bash
    git clone <repository-url>
    cd <repository-name>
    ```
2.  Install the required Python packages:
    ```bash
    pip install -r requirements.txt
    ```

### Running the Agent

To run the agent, simply execute the `run_agent.py` script:

```bash
python examples/run_agent.py
```

You should see output like this:
```
[MyTinkerableAgent] Hello from my custom agent!
```

### Tinkering

To change the agent's name or greeting message, simply edit the `config/settings.yaml` file. For example:

```yaml
agent:
  name: MyAwesomeAgent
  greeting_message: "Greetings from your customized agent!"
```

Run `python examples/run_agent.py` again to see your changes reflected.

```
[MyAwesomeAgent] Greetings from your customized agent!
```

## Next Steps

This is just the beginning! Here are some ideas for extending this agent:
- Add more properties to the `config/settings.yaml` file.
- Add new methods to the `GreeterTool` in `src/agent.py`.
- Create new tools for the agent to use.
- Implement a full ADK workflow with a language model in `examples/run_adk_agent.py`.

## Running the ADK Agent

This project now includes a second example that uses the Google Agent Development Kit (ADK) to run the agent. This is a more advanced setup that allows for more complex workflows and integration with language models.

### Prerequisites for ADK

- The same prerequisites as the simple agent.
- The `google-adk` package will be installed with the other requirements.

### Running the ADK Agent

To run the ADK agent, execute the `run_adk_agent.py` script:

```bash
python examples/run_adk_agent.py
```

You should see output like this:
```
Directly calling the tool's greet() method:
[MyTinkerableAgent] Hello from my custom agent!
```

**Note:** This example currently calls the agent's tool directly because it does not have a configured Language Model (LLM). In a real-world scenario, you would configure an LLM in the script to enable full agentic behavior.