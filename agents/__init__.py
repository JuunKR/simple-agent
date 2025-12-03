from typing import Protocol

class Model(Protocol):
    config: any
    n_calls: int
    
    def query(self, messages: list[dict[str, str]]) -> dict: ...
    def get_template_vars(self) -> dict[str, any]: ...

class Executor(Protocol):
    config : any
    def execute(self, command: str, cwd: str = "") -> dict[str, str]: ...

    def get_template_vars(self) -> dict[str, any]: ...
    

