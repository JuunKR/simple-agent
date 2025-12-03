import os
from agents.interactive_agent import InteractiveAgent, InteractiveAgentConfig
from models.litellm_model import LitellmModel
from executors.local import LocalEnvironment

from rich.console import Console
from rich.panel import Panel
from rich.prompt import Confirm
from prompt_toolkit import prompt
from utils import set_config

console = Console()

def main():
    if not os.getenv("GEMINI_API_KEY"):
        console.print("[bold red]GEMINI_API_KEY is not set[/bold red]")
        return

    use_custom = Confirm.ask("Use custom configuration?", default=True)
    
    agent_config_args, model_config_args, executor_config_args, run_kwargs = set_config(use_custom)

    agent = InteractiveAgent(
        model=LitellmModel(**model_config_args),
        executor=LocalEnvironment(**executor_config_args),
        **agent_config_args
    )

    console.print(Panel.fit("[bold blue]AI Agent Task Input[/bold blue]", border_style="blue"))
    task = prompt("Enter your task: ")
    
    if not task:
        console.print("[yellow]No task provided. Exiting.[/yellow]")
        return

    status, result = agent.run(task=task, **run_kwargs)
    console.print(f"[bold green]Status:[/bold green] {status}")
    console.print(f"[bold green]Result:[/bold green] {result}")

if __name__ == "__main__":
    main()
