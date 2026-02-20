from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from interface.panels.groups import Groups
class Wellcome:
    def __init__(self):
        self.console = Console()
    def print_wellcome(self):
        g = Groups()
        self.console.print(Panel(g.create_group("Gentoo IAI","An Interactive Automatic Installation utility for Gentoo Linux"," "),title="Wellcome"),justify="center")

        self.console.print(Panel(g.create_group(" ","This utility will lead you trough entire installation process in couple of sipmle steps"," Notice: it's better to be connected to internet with cable for succesfull installation"),title="About Installation Process"),justify="center")
        self.console.print(Panel("As some of next steps are inreversable, you should start only if you really would like to install Gentoo on your device", style="bold italic red",title="Attention"),justify="center")
        ayr = Prompt.ask("[bold]Are you ready to get started?(y/n)[/bold]")
        if ayr == "y":
            self.console.print(Panel("[bold yellow] Let's get started.[/bold yellow]\n[italic green]In case you'll find any bug, please report it on email pospk65@gmail.com[/italic green]"),justify="center")
            return 0
        else:
            print("Thanks for using this program\n")
            return 1