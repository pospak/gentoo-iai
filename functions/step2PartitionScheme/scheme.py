from InquirerPy import inquirer
from InquirerPy.base.control import Choice




class Scheme:
    def select_scheme(self):
        action = inquirer.select(
        message="",
        choices=[
            Choice(value="one",name="/ and /home on 1 partition (Default)"),
            Choice(value="separed",name="/ and /home separed"),
            Choice(value="manual", name="Something else (an additional step will appear)"),
        ],
        default="one"
        ).execute()
        return action
    
    def select_swap_size(self):
        action = inquirer.select(
        message="",
        choices=[
            Choice(value="auto",name="Set swap size automatically by detected RAM size."),
            Choice(value="manual",name="Set swap size manualy"),
            Choice(value="return", name="Return to previous step")
        ],
        default="auto"
        ).execute()
        return action
    #odkomentovat až se bude reálně používat - teď jsem to zakopal aby na mě neřvalo VSC
    #def auto_swap_set(self):
        