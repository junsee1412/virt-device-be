from typing import List, Annotated
import schema
import os
import random
from virt_db import virt_db
from mind_utils import IPAddress, random_float
from datetime import datetime
from fastapi import Depends, HTTPException, status, Query, responses
from uuid import UUID, getnode as get_mac


def get_info():
    ntp = datetime.now()
    ntp_formated = ntp.strftime("%d-%m-%Y %H:%M:%S")
    db = virt_db()
    system = db.get_system()
    network = db.get_network()
    lan = db.get_lan()
    wan = db.get_wan()
    if system[3] == False:
        ntp_formated = False

    network_mode = ("AP", "STA", "STA_AP", "ETH", "ETH_AP", "GSM", "GSM_AP")

    info = schema.Info(
        product="EP485EWG",
        version="2025.11.18:0023",
        uptime="525:38:31",
        ntp=ntp_formated,
        free_memory=118,
        protocol="MQTT",
        hostname=system[1],
        mode=network_mode[network[0]],
        ssid=network[2],
        rssi=-42,
        lan_ip=IPAddress(lan[0]).as_string(),
        wan_ip=IPAddress(wan[1]).as_string(),
        mac=":".join(("%012X" % get_mac())[i : i + 2] for i in range(0, 12, 2)),
    )
    return info


def get_system():
    system = virt_db().get_system()
    system = schema.SystemConfig(
        auth=system[0], hostname=system[1], port=system[2], ntp=system[3]
    )
    return system


def save_system(system: schema.SystemConfig):
    virt_db().save_system(
        auth=system.auth, hostname=system.hostname, port=system.port, ntp=system.ntp
    )
    return schema.Message(message="OK")


def get_auth():
    auth = virt_db().get_auth()
    return {"user": auth[0], "pass": auth[1]}


def save_auth(auth: schema.AuthConfig):
    virt_db().save_auth(username=auth.user, password=auth.password)
    return schema.Message(message="OK")


def get_mqtt():
    mqtt = virt_db().get_mqtt()
    return {
        "id": mqtt[0],
        "user": mqtt[1],
        "pass": mqtt[2],
        "host": mqtt[3],
        "port": mqtt[4],
        "attrfreq": mqtt[5],
        "telefreq": mqtt[6],
        "keepalive": mqtt[7],
    }


def save_mqtt(mqtt: schema.MQTTConfig):
    virt_db().save_mqtt(
        id=mqtt.id,
        user=mqtt.user,
        password=mqtt.password,
        host=mqtt.host,
        port=mqtt.port,
        attr=mqtt.attrfreq,
        tele=mqtt.telefreq,
        keepalive=mqtt.keepalive,
    )
    return schema.Message(message="OK")


def get_modbus():
    modbus = virt_db().get_modbus()
    modbus = schema.ModbusConfig(
        baudrate=modbus[0], databit=modbus[1], stopbit=modbus[2], parity=modbus[3]
    )
    return modbus


def save_modbus(modbus: schema.ModbusConfig):
    virt_db().save_modbus(
        baudrate=modbus.baudrate.value,
        databit=modbus.databit,
        stopbit=modbus.stopbit,
        parity=modbus.parity,
    )
    return schema.Message(message="OK")


def get_ntp():
    ntp = virt_db().get_ntp()
    ntp = schema.TimeConfig(tz=ntp[0], hosts=[ntp[1], ntp[2], ntp[3]])
    return ntp


def save_ntp(ntp: schema.TimeConfig):
    hosts = ["", "", ""]
    idx = 0
    for host in ntp.hosts:
        if idx >= 3:
            break
        hosts[idx] = host
        idx += 1
    virt_db().save_ntp(tz=ntp.tz, host1=hosts[0], host2=hosts[1], host3=hosts[2])
    return schema.Message(message="OK")


def get_network():
    network = virt_db().get_network()
    network = schema.NetworkConfig(
        mode=schema.NetworkMode(network[0]),
        anp=schema.NetworkANP(network[1]),
        sta=schema.NetworkSTA.model_validate({"ssid": network[2], "pass": network[3]}),
        ap=schema.NetworkAP.model_validate({"pass": network[4]}),
    )
    return network


def save_network(network: schema.NetworkConfig):
    virt_db().save_network(
        mode=network.mode.value,
        anp=network.anp.value,
        sta_ssid=network.sta.ssid,
        sta_pass=network.sta.password,
        ap_pass=network.ap.password,
    )
    return schema.Message(message="OK")


def get_wan():
    wan = virt_db().get_wan()
    dhcp = wan[0]
    ip = IPAddress(wan[1]).as_string()
    mask = IPAddress(wan[2]).as_string()
    gw = IPAddress(wan[3]).as_string()
    dns = IPAddress(wan[4]).as_string()
    wan = schema.WanConfig(dhcp=dhcp, ip=ip, mask=mask, gw=gw, dns=dns)
    return wan


def save_wan(wan: schema.WanConfig):
    ip = IPAddress()
    mask = IPAddress()
    gw = IPAddress()
    dns = IPAddress()
    ip.from_string(wan.ip)
    mask.from_string(wan.mask)
    gw.from_string(wan.gw)
    dns.from_string(wan.dns)
    virt_db().save_wan(
        dhcp=wan.dhcp,
        ip=ip.as_int(),
        mask=mask.as_int(),
        gw=gw.as_int(),
        dns=dns.as_int(),
    )
    return schema.Message(message="OK")


def get_lan():
    lan = virt_db().get_lan()
    ip = IPAddress(lan[0]).as_string()
    ip_start = IPAddress(lan[1]).as_string()
    mask = IPAddress(lan[2]).as_string()
    gw = IPAddress(lan[3]).as_string()
    dns = IPAddress(lan[4]).as_string()
    lan = schema.LanConfig(ip=ip, ip_start=ip_start, mask=mask, gw=gw, dns=dns)
    return lan


def save_lan(lan: schema.LanConfig):
    ip = IPAddress()
    ip_start = IPAddress()
    mask = IPAddress()
    gw = IPAddress()
    dns = IPAddress()
    ip_is_true = ip.from_string(lan.ip)
    ip_start_is_true = ip_start.from_string(lan.ip_start)
    mask_is_true = mask.from_string(lan.mask)
    gw_is_true = gw.from_string(lan.gw)
    dns_is_true = dns.from_string(lan.dns)
    if not ip_is_true or not ip_start_is_true or not mask_is_true or not gw_is_true or not dns_is_true:
        return schema.Message(message="Error")
    virt_db().save_lan(
        ip=ip.as_int(),
        ip_start=ip_start.as_int(),
        mask=mask.as_int(),
        gw=gw.as_int(),
        dns=dns.as_int(),
    )
    return schema.Message(message="OK")


def get_devices():
    devices = virt_db().get_devices()
    devices = (schema.Device(id=dev[0], device=dev[1]) for dev in devices)
    return devices


def save_devices(devices: List[schema.Device]):
    ids = []
    devs = []
    for dev in devices:
        if dev.id in ids:
            continue
        ids.append(dev.id)
        devs.append(dev.model_dump())
    virt_db().save_devices(devs)
    return schema.Message(message="OK")


def get_groups():
    groups = virt_db().get_groups()
    groups = (
        schema.GroupItem(
            func=gr[0],
            offset=gr[1],
            device_ids=(id for id in gr[2]),
            size=gr[3],
            keys=(
                schema.KeyItem(offset=key[0], key=key[1], type=schema.DataType(key[2]))
                for key in gr[4]
            ),
        )
        for gr in groups
    )
    return groups


def save_groups(groups: List[schema.GroupItem]):
    devices = virt_db().get_devices()
    dev_ids = [id[0] for id in devices]
    grs = []
    for gr in groups:
        # gr.device_ids = [id for id in gr.device_ids if id in dev_ids]
        # gr.keys = process_keys(offset=gr.offset, size=gr.size, keys=gr.keys)
        grs.append(
            {
                "func": gr.func.value,
                "offset": gr.offset,
                "device_ids": [id for id in gr.device_ids if id in dev_ids],
                "size": gr.size,
                "keys": process_keys(size=gr.size, keys=gr.keys),
            }
        )
    virt_db().save_groups(grs)
    return schema.Message(message="OK")


def process_keys(size: int, keys: List[schema.KeyItem]):
    idx = 0
    key_names = []
    processed = []
    for key in keys:
        if idx >= 8:
            break
        if data_type_size(key.type) + key.offset <= size and key.key not in key_names:
            key_names.append(key.key)
            processed.append(
                {"offset": key.offset, "key": key.key, "type": key.type.value}
            )
        idx += 1
    return processed


def data_type_size(type: schema.DataType):
    if (
        type == schema.DataType.BOOLEAN
        or type == schema.DataType.I16_AB
        or type == schema.DataType.I16_BA
        or type == schema.DataType.U16_AB
        or type == schema.DataType.U16_BA
    ):
        return 1
    elif (
        type == schema.DataType.I32_ABCD
        or type == schema.DataType.I32_DCBA
        or type == schema.DataType.I32_BADC
        or type == schema.DataType.I32_CDAB
        or type == schema.DataType.U32_ABCD
        or type == schema.DataType.U32_DCBA
        or type == schema.DataType.U32_BADC
        or type == schema.DataType.U32_CDAB
        or type == schema.DataType.F32_ABCD
        or type == schema.DataType.F32_DCBA
        or type == schema.DataType.F32_BADC
        or type == schema.DataType.F32_CDAB
    ):
        return 2
    elif (
        type == schema.DataType.I64_2ABCD
        or type == schema.DataType.I64_2DCBA
        or type == schema.DataType.I64_2BADC
        or type == schema.DataType.I64_2CDAB
        or type == schema.DataType.U64_2ABCD
        or type == schema.DataType.U64_2DCBA
        or type == schema.DataType.U64_2BADC
        or type == schema.DataType.U64_2CDAB
        or type == schema.DataType.F64_2ABCD
        or type == schema.DataType.F64_2DCBA
        or type == schema.DataType.F64_2BADC
        or type == schema.DataType.F64_2CDAB
    ):
        return 4


def read_modbus_regs(query: Annotated[schema.ReadModbusRegsParam, Query()]):
    print(query)
    data = [0]
    if query.func == schema.ModbusFunc.READ_COILS or query.func == schema.ModbusFunc.READ_COILS:
        data = [random.randint(0, 1) for i in range(query.size)]
    else:
        data = [random.randint(0, 65535) for i in range(query.size)]
    return schema.ReadModbusResponse(
        code=random.choice(list(schema.ModbusCode)),
        data=data
    )


def read_modbus_group(query: Annotated[schema.ReadModbusGroupParams, Query()]):
    db = virt_db()
    groups = db.get_groups()
    groups = list(groups)
    if query.group_idx > len(groups):
        return responses.JSONResponse(
            content=schema.Message(message="Not Found Index").model_dump(),
            status_code=404,
        )
    if query.id not in groups[query.group_idx][2]:
        return responses.JSONResponse(
            content=schema.Message(message="Not Found ID in Group").model_dump(),
            status_code=404,
        )
    return {key[1]: random.uniform(1, 400) for key in groups[query.group_idx][4]}


def apply():
    virt_db().apply()
    return schema.Message(message="OK")


def backup():
    file_path = "./conf-main.json"
    if os.path.isfile(file_path):
        file_name = "EP485EWG.json"
        return responses.FileResponse(
            file_path, media_type="application/octet-stream", filename=file_name
        )
    raise HTTPException(404, "Backup file not found")


def restore():
    return schema.Message(message="OK")


def reset():
    virt_db().reset()
    return schema.Message(message="OK")


def restart():
    return schema.Message(message="Restaring")


def refactory():
    db = virt_db()
    db.save_system(False, "MIND_EP485EWG", 80, False)
    db.save_auth("admin", "admin")
    db.save_ntp(7, "pool.ntp.org", "pool.ntp.org", "pool.ntp.org")
    db.save_modbus(9600, 8, 1, 0)
    db.save_mqtt("", "", "", "iot.mindiot.vn", 1883, 5, 300, 60)
    db.save_devices([])
    db.save_groups([])
    db.save_network(0, 0, "IOTMIND", "mindprojects", "mindintern")
    db.save_wan(True, 0, 0, 0, 0)
    db.save_lan(17082560, 33859776, 16777215, 17082560, 134744072)
    apply()
    return schema.Message(message="OK")

def publish_toggle():
    return schema.IsPublish(is_publish=random.choice([True, False]))

def publish_state():
    return schema.IsPublish(is_publish=random.choice([True, False]))
