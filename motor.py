import asyncio
from emergency_button import check
import emergency_button

class Motor:

    def __init__(self,name):
        self.name=name
        self.start=False

    async def starts(self):
        check.clear()
        self.start=True

    async def move_to(self,rotation,angle):
        # print("X/Y/z motor started")
        # emergency_button.currently_running_motor=self.name
        # print(currently_running_motor)
        try:
            await asyncio.wait_for(asyncio.to_thread(self.move, rotation, angle),timeout=2)
        except Exception as e:
            print(f"motor movement stopped - {e}")


    async def move_jog(self,rotation,angle):
        # print("theta motor jog")
        # emergency_button.currently_running_motor=self.name
        # print(currently_running_motor)
        try:
            await asyncio.to_thread(self.jog, rotation, angle)
        except Exception as e:
            print(f"motor movement stopped - {e}")

    async def _move_to(self):
        print("X/Y motor started")
        emergency_button.currently_running_motor = self.name
        for i in range(0,2000000000000000000):
            print(i)
            if check.isSet():
                break

    def move(self, rotation, angle):

        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)

        async def run_in_thread():

            await self._move_to()

        loop.run_until_complete(run_in_thread())
        loop.close()

    def jog(self, rotation, angle):

        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)

        async def run_in_threads():

            await self._move_jog()

        loop.run_until_complete(run_in_threads())
        loop.close()