from typing import List, Optional
import controller, schema
from fastapi import APIRouter, Depends

router = APIRouter()


@router.get("/info", response_model=schema.Info)
def get_info(data=Depends(controller.get_info)):
    return data


@router.get("/system", response_model=schema.SystemConfig)
def get_system(data=Depends(controller.get_system)):
    return data


@router.post("/system", response_model=schema.Message)
def save_system(data=Depends(controller.save_system)):
    return data


@router.get("/auth", response_model=schema.AuthConfig)
def get_auth(data=Depends(controller.get_auth)):
    return data


@router.post("/auth", response_model=schema.Message)
def save_auth(data=Depends(controller.save_auth)):
    return data


@router.get("/mqtt", response_model=schema.MQTTConfig)
def get_mqtt(data=Depends(controller.get_mqtt)):
    return data


@router.post("/mqtt", response_model=schema.Message)
def save_mqtt(data=Depends(controller.save_mqtt)):
    return data


@router.get("/modbus", response_model=schema.ModbusConfig)
def get_modbus(data=Depends(controller.get_modbus)):
    return data


@router.post("/modbus", response_model=schema.Message)
def save_modbus(data=Depends(controller.save_modbus)):
    return data


@router.get("/modbus/read")
def read_modbus_regs(data=Depends(controller.read_modbus_regs)):
    return data


@router.get("/modbus/group")
def read_modbus_group(data=Depends(controller.read_modbus_group)):
    return data


@router.get("/ntp", response_model=schema.TimeConfig)
def get_ntp(data=Depends(controller.get_ntp)):
    return data


@router.post("/ntp", response_model=schema.Message)
def save_ntp(data=Depends(controller.save_ntp)):
    return data


@router.get("/network", response_model=schema.NetworkConfig)
def get_network(data=Depends(controller.get_network)):
    return data


@router.post("/network", response_model=schema.Message)
def save_network(data=Depends(controller.save_network)):
    return data


@router.get("/wan", response_model=schema.WanConfig)
def get_wan(data=Depends(controller.get_wan)):
    return data


@router.post("/wan", response_model=schema.Message)
def save_wan(data=Depends(controller.save_wan)):
    return data


@router.get("/lan", response_model=schema.LanConfig)
def get_lan(data=Depends(controller.get_lan)):
    return data


@router.post("/lan", response_model=schema.Message)
def save_lan(data=Depends(controller.save_lan)):
    return data


@router.get("/devices", response_model=List[schema.Device])
def get_devices(data=Depends(controller.get_devices)):
    return data


@router.post("/devices", response_model=schema.Message)
def save_device(data=Depends(controller.save_devices)):
    return data


@router.get("/groups", response_model=List[schema.GroupItem])
def get_groups(data=Depends(controller.get_groups)):
    return data


@router.post("/groups", response_model=schema.Message)
def save_groups(data=Depends(controller.save_groups)):
    return data


@router.get("/apply", response_model=schema.Message)
def apply(data=Depends(controller.apply)):
    return data

@router.get("/reset", response_model=schema.Message)
def reset(data=Depends(controller.reset)):
    return data

@router.get("/refactory", response_model=schema.Message)
def refactory(data=Depends(controller.refactory)):
    return data

@router.get("/publish/toggle", response_model=schema.IsPublish)
def publish_toggle(data=Depends(controller.publish_toggle)):
    return data

@router.get("/publish/state", response_model=schema.IsPublish)
def publish_state(data=Depends(controller.publish_state)):
    return data