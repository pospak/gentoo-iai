from rich.console import Group
from rich.text import Text

class Groups:
    def create_group(self,header_str,staus_str,info_str):
        header = Text(f"{header_str}", style="bold cyan", justify="center")
        status_line = Text(f"{staus_str}")
        info_line = Text(f"{info_str}")



        group = Group(
        header,
        Text("─" * 30, style="dim", justify="center"),
        status_line,
        info_line,
        )
        return group