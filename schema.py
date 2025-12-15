from click import group
from pydantic import BaseModel, Field
from typing import List, Optional, Union, Literal
from enum import Enum


class NetworkMode(Enum):
    AP = 0
    STA = 1
    STA_AP = 2
    ETH = 3
    ETH_AP = 4
    GSM = 5
    GSM_AP = 6


class NetworkANP(Enum):
    v_internet = 0
    e_connect = 1
    m3_world = 2
    m_wap = 3


class ModbusFunc(Enum):
    READ_COILS = 1
    READ_DISCRETE_INPUTS = 2
    READ_HOLDING_REGISTERS = 3
    READ_INPUT_REGISTERS = 4


class DataType(Enum):
    BOOLEAN = 0
    I16_AB = 1
    I16_BA = 2
    U16_AB = 3
    U16_BA = 4
    I32_ABCD = 5
    I32_DCBA = 6
    I32_BADC = 7
    I32_CDAB = 8
    U32_ABCD = 9
    U32_DCBA = 10
    U32_BADC = 11
    U32_CDAB = 12
    F32_ABCD = 13
    F32_DCBA = 14
    F32_BADC = 15
    F32_CDAB = 16
    I64_2ABCD = 17
    I64_2DCBA = 18
    I64_2BADC = 19
    I64_2CDAB = 20
    U64_2ABCD = 21
    U64_2DCBA = 22
    U64_2BADC = 23
    U64_2CDAB = 24
    F64_2ABCD = 25
    F64_2DCBA = 26
    F64_2BADC = 27
    F64_2CDAB = 28


class ModbusCode(Enum):
    SUCCESS = 0
    ILLEGAL_FUNCTION = 1
    ILLEGAL_ADDRESS = 2
    ILLEGAL_VALUE = 3
    SLAVE_FAILURE = 4
    ACKNOWLEDGE = 5
    SLAVE_DEVICE_BUSY = 6
    MEMORY_PARITY_ERROR = 8
    PATH_UNAVAILABLE = 10
    DEVICE_FAILED_TO_RESPOND = 11
    GENERAL_FAILURE = 225
    DATA_MISMACH = 226
    UNEXPECTED_RESPONSE = 227
    TIMEOUT = 228
    CONNECTION_LOST = 229
    CANCEL = 230
    PASSTHROUGH = 231
    FORCE_PROCESS = 232


class Baudrate(Enum):
    BR300 = 300
    BR600 = 600
    BR1200 = 1200
    BR2400 = 2400
    BR4800 = 4800
    BR9600 = 9600
    BR19200 = 19200
    BR38400 = 38400
    BR57600 = 57600
    BR115200 = 115200
    BR230400 = 230400


class Info(BaseModel):
    product: str
    version: str
    ntp: Union[str, bool] = False
    uptime: str
    free_memory: int
    protocol: str
    hostname: str
    mode: str
    ssid: str
    rssi: int
    lan_ip: str
    wan_ip: str
    mac: str


class SystemConfig(BaseModel):
    auth: bool
    hostname: str
    port: int = Field(ge=0)
    ntp: bool


class AuthConfig(BaseModel):
    user: str
    password: str = Field(alias="pass")


class TimeConfig(BaseModel):
    tz: int
    hosts: List[str]


class ModbusConfig(BaseModel):
    baudrate: Baudrate
    databit: int = Field(ge=7, le=8)
    stopbit: int = Field(ge=1, le=2)
    parity: int = Field(ge=0, le=3)


class MQTTConfig(BaseModel):
    host: str
    port: int = Field(gt=0)
    id: Optional[str] = None
    user: Optional[str] = None
    password: Optional[str] = Field(alias="pass", default="")
    keepalive: int
    attrfreq: int
    telefreq: int


class NetworkAP(BaseModel):
    password: str = Field(alias="pass", default="")


class NetworkSTA(NetworkAP):
    ssid: str = ""


class NetworkConfig(BaseModel):
    mode: NetworkMode
    anp: NetworkANP
    sta: NetworkSTA
    ap: NetworkAP


class WanConfig(BaseModel):
    dhcp: bool
    ip: str
    mask: str
    gw: str
    dns: str


class LanConfig(BaseModel):
    ip: str
    ip_start: str
    mask: str
    gw: str
    dns: str = "8.8.8.8"


class KeyItem(BaseModel):
    offset: int = Field(ge=0)
    key: str
    type: DataType


class GroupItem(BaseModel):
    func: ModbusFunc
    offset: int = Field(ge=0)
    size: int
    device_ids: List[int]
    keys: List[KeyItem]


class Device(BaseModel):
    id: int = Field(gt=0, lt=255)
    device: str


class Message(BaseModel):
    message: Optional[str] = None
    # error: Optional[str] = None


class Error(BaseModel):
    error: Optional[str] = None


class ReadModbusResponse(BaseModel):
    code: ModbusCode
    data: List[int]


class ReadModbusRegsParam(BaseModel):
    id: int = Field(ge=0, le=255)
    func: int = Field(ge=1, le=4)
    offset: int = Field(ge=0)
    size: int = Field(ge=1,le=32)


class ReadModbusGroupParams(BaseModel):
    group_idx: int = Field(ge=0)
    id: int = Field(ge=0, le=255)

class IsPublish(BaseModel):
    is_publish: bool