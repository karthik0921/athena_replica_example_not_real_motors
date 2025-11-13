import asyncio
from motor import Motor
from emergency_button import check

class Motor_z(Motor):

    def __init__(self,name):

        super().__init__(name)

    async def _move_to(self):
        if self.start == False:
            return f"{self.name} not initialized"
        print(f"z motor started")
        for i in range(0,100000000000):
            print(i)
            if check.isSet():
                break