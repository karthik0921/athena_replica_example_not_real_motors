import asyncio
from emergency_button import check
from motor import Motor
import emergency_button

class theta(Motor):

    def __init__(self,name):

        super().__init__(name)

    async def _move_jog(self):
        if self.start == False:
            return f"{self.name} not initialized"
        emergency_button.currently_running_motor = self.name
        print("theta motor jog")
        for i in range(0,100000000):
            print(i)
            if check.isSet():
                break
