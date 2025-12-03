from rich.console import Console
from rich.prompt import Prompt
from pathlib import Path
import yaml

console = Console()
def set_config(use_custom: bool):
    agent_config = {}
    model_config = {'model_kwargs': {'temperature': 0.0, 'drop_params': True}, 'model_name': 'gemini/gemini-2.5-pro'}
    executor_config = {}
    run_kwargs = {}

    if not use_custom:
        return agent_config, model_config, executor_config, run_kwargs

    config_path = Path("config/custom.yaml")
    if config_path.exists():
        try:
            config_data = yaml.safe_load(config_path.read_text())
            
            if "agent" in config_data:
                agent_config = config_data["agent"]
            
            if "model" in config_data:
                model_config.update(config_data["model"])
                
            if "executor" in config_data:
                executor_config = config_data["executor"]

            console.print("[green]Loaded custom configuration.[/green]")
            
            language_choices = ["Korean", "English", "Japanese", "Chinese"]
            selected_language = Prompt.ask("Select language", choices=language_choices, default="Korean")
            run_kwargs["language"] = selected_language
        except Exception as e:
            console.print(f"[red]Failed to load config: {e}[/red]")
    else:
            console.print("[yellow]config/custom.yaml not found. Using default.[/yellow]")
            
    return agent_config, model_config, executor_config, run_kwargs