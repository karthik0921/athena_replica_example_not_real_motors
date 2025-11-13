import asyncio
import time

from fastapi import APIRouter,status
from fastapi import WebSocket
import emergency_button
from emergency_button import check
from motor import Motor
from motor_z import Motor_z
from theta import theta


router= APIRouter()

x=Motor("x")
y=Motor("y")
z=Motor_z("z")
theta=theta("theta")

all_motors=[]

async def initialize_all_motors():

    await x.starts()
    await y.starts()
    await z.starts()
    await theta.starts()

    all_motors=["x","y","z","theta"]

@router.get("/running_motor")
async def running_motor():

    return {"motor name":emergency_button.currently_running_motor}


@router.post("/all_motors")
async def all_motor_initialize():

    await initialize_all_motors()

    return "all_motors initialized"

@router.post("/run_test")
async  def run_test():

    await x.move_to(10,2)
    print("x finished")
    # time.sleep(5)
    await y.move_to(10,2)
    print("y finished")
    # time.sleep(5)
    await z.move_to(10, 2)
    print("z finished")
    # time.sleep(5)
    await theta.move_jog(10, 2)
    # print("theta finished")

    task=asyncio.all_tasks()

    for t in task:
        # if t.get_coro().__name__=="stop_actions":
            print(f"  - {t.get_name()}  | done={t.done()} | cancelled={t.cancelled()} | coro={t.get_coro().__name__}")

    return "done"

@router.post("/x_in")
async def x_initialize():
    await x.starts()
    all_motors.append("x")
    # print(x.emergency_button,x.check,x.stop_task)

    return "x_initialized"

@router.post("/y_in")
async def y_initialize():
    await y.starts()
    all_motors.append("y")
    # print(y.emergency_button, y.check, y.stop_task)
    return "y_initialized"

@router.post("/z_in")
async def z_initialize():
    await z.starts()
    all_motors.append("z")
    # print(z.emergency_button, z.check, z.stop_task)
    return "z_initialized"

@router.post("/theta_in")
async def theta_initialize():
    await theta.starts()
    all_motors.append("theta")
    # print(z.emergency_button, z.check, z.stop_task)
    return "theta_initialized"

@router.post("/x_motor_move",status_code=status.HTTP_200_OK)
async def x_motor():

    if x.start==False:
        return "x motor not started"

    await x.move_to(10,2)
    return "x-activated"

@router.post("/y_motor_move",status_code=status.HTTP_200_OK)
async def y_motor():

    if y.start==False:
        return "y motor not started"

    await y.move_to(10,2)
    return "y-activated"

@router.post("/z_motor_move",status_code=status.HTTP_200_OK)
async def z_motor():

    if z.start==False:
        return "z motor not started"
    await z.move_to(10,2)
    return "z-activated"

@router.post("/theta_motor_jog",status_code=status.HTTP_200_OK)
async def theta_motor():

    if theta.start==False:
        return "theta motor not started"
    await theta.move_jog(10,2)
    return "theta-activated"


@router.post("/value_change",status_code=status.HTTP_200_OK)
async def value_change():
    x.start = False
    y.start = False
    z.start = False
    theta.start = False
    check.set()
    return "changed"

@router.get("/value",status_code=status.HTTP_200_OK)
async def value():
   # return x.emergency_button

    return check.isSet()





@router.websocket("/ws")
async def websocket_endpoint(websocket:WebSocket):

    try:

        await websocket.accept()

        while True:
            data=await websocket.receive_text()

            data=data.split(" ")

            if len(data)==2:
                if data[0]=="initialize":
                    await initialize_all_motors()
                    await websocket.send_text(f"All motors initialized")
                elif data[0]=="run" and data[1]=="theta" :
                    await theta.move_jog(10,2)
                    await websocket.send_text("theta move completed")
                elif data[0]=="run" :
                    if data[1]=="x":
                        await x.move_to(10, 2)
                    elif data[1]=="y":
                        await y.move_to(10,2)
                    else:
                        await z.move_to(10,2)
                    await websocket.send_text(f"{data[1]} move completed")
            else:
                await websocket.send_text("connection finished")
                break



    except Exception as e:
        print(e)




