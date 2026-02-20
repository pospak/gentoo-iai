
import subprocess as sb

from InquirerPy import inquirer
from InquirerPy.base.control import Choice
from InquirerPy.separator import Separator
class Ping:

    def test_connection(self):
        try:
            sb.run(["ping", "-c", "1", "-W", "2", "google.com"],
                check=True,
                stdout=sb.DEVNULL,
                stderr=sb.DEVNULL)
            return True
        except sb.CalledProcessError:
           return False
       
    def exception_choices(self):
        action = inquirer.select(
        message="What should we do now:",
        choices=[
            Choice(value="tia",name="Try to execute the check again"),
            Choice(value="wifi",name="Try to connect you to wifi"),
            Choice(value="quit", name="Exit Installation"),
        ],
        default="quit"
        ).execute()
        return action
    
   