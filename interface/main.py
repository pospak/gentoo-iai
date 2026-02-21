from functions.step0Wellcome.welcome import Wellcome
from functions.step1TestConnection.ping import Ping
from functions.step1TestConnection.wifi import Wifi
from functions.step2PartitionScheme.scheme import Scheme
from rich.console import Console
from rich.panel import Panel
import sys
from interface.panels.groups import Groups
from rich.text import Text
from InquirerPy import inquirer
console = Console()



def main():
    g=Groups()
#************************************************* Step 0 ******************************************************************************************************************
    wellcome = Wellcome()
    if wellcome.print_wellcome() == 1:
        sys.exit(0)
    else:
#************************************************* Step 1 ******************************************************************************************************************
        console.print(Panel("[bold green] First of all we need to check if you're online[/bold green]\n[italic]This shouldn't take long[/italic]",title="Step 1"),justify="center")
        ping = Ping()
        ping.test_connection()
        next_step = "tia" #Try It Again
        while ping.test_connection() == False and next_step == "tia":
            
            console.print(Panel("[bold red]There's something wrong with your internet connection![/bold red]\n[italic]Tip: you should check, if cable is connected properly[/italic]",title="Error"),justify="center")
            
            what_should_we_do = ping.exception_choices()

            match what_should_we_do:
                case "tia":
                    next_step = "tia"
                case "wifi":
                    
                    console.print(Panel(g.create_group("Wifi Settings Enviroment","Please wait while we scanning nearest networks","This shouldn't take long")),justify="center")
                    wifi = Wifi()
                    start_service = wifi.start_service()
                    if start_service == True:
                        adapter =  wifi.get_wifi_adapter()
                        if adapter != False:
                            console.print(Text(f"{adapter[0]} was succesfully detected. Wait another second ;-)",style="green italic"),justify="center")
                            list = wifi.get_networks(adapter[0])
                            if len(list) > 0:
                                selected_ssid = inquirer.select(
                                            message="Choose wifi network",
                                            choices=list,
                                            ).execute()
                                password = inquirer.secret(
                                            message=f"Please enter password for {selected_ssid}:",
                                            ).execute()
                                if wifi.connect(adapter[0],selected_ssid,password):
                                    ping.test_connection()
                                else:
                                    console.print(Panel("We couldn't connect you to selected network!", style="bold italic red",title="ERROR"),justify="center")
                                    continue    
                            else:
                                console.print(Panel("We couldn't find any nearest networks!", style="bold italic red"),justify="center")
                                continue
                        else:
                            console.print(Panel("We couldn't find any adapter installed in your device!", style="bold italic red"),justify="center")
                            continue
                    
                    else:
                        continue
                case "quit":
                    sys.exit(1)
#************************************************* Step 2 ******************************************************************************************************************
        while True: 
            console.print(Panel("[bold green]Now choose partition scheme[/bold green]\n[italic]Tip: If you're not sure what to choose, leave the default there ;)[/italic]",title="Step 2"),justify="center")
            scheme = Scheme()
            partitions  = scheme.select_scheme()

       
            if partitions == "manual":
                print("Next step will appear!")
            console.print(Panel("[bold green]Now choose size of swap partition[/bold green]\n[italic]Tip: If you're not sure what to choose, leave default there ;)[/italic]",title="Step 2.5"),justify="center")
            swap = scheme.select_swap_size()
            if swap == "manual":
                print("next step will appear!")
            if swap != "return":
                break
    