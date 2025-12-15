import json
from os import system


class virt_db:
    def __init__(self) -> None:
        self.db = {}
        self.load()

    def full(self) -> dict:
        return self.db

    def apply(self):
        with open("./conf-main.json", "w") as file:
            file.write(json.dumps(self.db))

    def load(self):
        with open("./conf-run.json", "r") as file:
            conf = file.read()
            self.db = json.loads(conf)

    def save_run(self):
        with open("./conf-run.json", "w") as file:
            file.write(json.dumps(self.db))

    def reset(self):
        with open("./conf-main.json", "r") as main:
            with open("./conf-run.json", "w") as run:
                run.write(main.read())

    def get_system(self):
        system = self.db.get("system")
        if system:
            return system["auth"], system["hostname"], system["port"], system["ntp"]
        else:
            return False, "", 80, False

    def save_system(self, auth: bool, hostname: str, port: int, ntp: bool):
        system = self.db.get("system")
        system["auth"] = auth
        system["hostname"] = hostname
        system["port"] = port
        system["ntp"] = ntp
        self.save_run()

    def get_auth(self):
        auth = self.db.get("auth")
        if auth:
            return auth["user"], auth["pass"]
        else:
            return "", ""

    def save_auth(self, username: str, password: str):
        auth = self.db.get("auth")
        auth["user"] = username
        auth["pass"] = password
        self.save_run()

    def get_mqtt(self):
        mqtt = self.db.get("mqtt")
        if mqtt:
            return (
                mqtt["id"],
                mqtt["user"],
                mqtt["pass"],
                mqtt["host"],
                mqtt["port"],
                mqtt["attrfreq"],
                mqtt["telefreq"],
                mqtt["keepalive"],
            )
        else:
            return "", "", "", "", 1883, 60, 300, 60

    def save_mqtt(
        self,
        id: str,
        user: str,
        password: str,
        host: str,
        port: int,
        attr: int,
        tele: int,
        keepalive: int,
    ):
        mqtt = self.db.get("mqtt")
        mqtt["id"] = id
        mqtt["user"] = user
        mqtt["pass"] = password
        mqtt["host"] = host
        mqtt["port"] = port
        mqtt["attrfreq"] = attr
        mqtt["telefreq"] = tele
        mqtt["keepalive"] = keepalive
        self.save_run()

    def get_modbus(self):
        modbus = self.db.get("modbus")
        if modbus:
            return (
                modbus["baudrate"],
                modbus["databit"],
                modbus["stopbit"],
                modbus["parity"],
            )
        else:
            return 9600, 8, 1, 0

    def save_modbus(self, baudrate: int, databit: int, stopbit: int, parity: int):
        modbus = self.db.get("modbus")
        modbus["baudrate"] = baudrate
        modbus["databit"] = databit
        modbus["stopbit"] = stopbit
        modbus["parity"] = parity
        self.save_run()

    def get_ntp(self):
        ntp = self.db.get("ntp")
        if ntp:
            return ntp["tz"], ntp["hosts"][0], ntp["hosts"][1], ntp["hosts"][2]
        else:
            return 7, "pool.ntp.org", "pool.ntp.org", "pool.ntp.org"

    def save_ntp(self, tz: int, host1: str, host2: str, host3: str):
        ntp = self.db.get("ntp")
        ntp["tz"] = tz
        ntp["hosts"][0] = host1
        ntp["hosts"][1] = host2
        ntp["hosts"][2] = host3
        self.save_run()

    def get_network(self):
        network = self.db.get("wifi")
        if network:
            return (
                network["mode"],
                network["anp"],
                network["sta"]["ssid"],
                network["sta"]["pass"],
                network["ap"]["pass"],
            )
        else:
            return 0, 0, "IOTMIND", "modehighbard", "modehighbard"

    def save_network(
        self, mode: int, anp: int, sta_ssid: str, sta_pass: str, ap_pass: str
    ):
        network = self.db.get("wifi")
        network["mode"] = mode
        network["anp"] = anp
        network["sta"]["ssid"] = sta_ssid
        network["sta"]["pass"] = sta_pass
        network["ap"]["pass"] = ap_pass
        self.save_run()

    def get_lan(self):
        lan = self.db.get("lan")
        if lan:
            return lan["ip"], lan["ip_start"], lan["mask"], lan["gw"], lan["dns"]
        else:
            return 17082560, 33859776, 16777215, 17082560, 134744072

    def save_lan(self, ip: int, ip_start: int, mask: int, gw: int, dns: int):
        lan = self.db.get("lan")
        lan["ip"] = ip
        lan["ip_start"] = ip_start
        lan["mask"] = mask
        lan["gw"] = gw
        lan["dns"] = dns
        self.save_run()

    def get_wan(self):
        wan = self.db.get("wan")
        if wan:
            return wan["dhcp"], wan["ip"], wan["mask"], wan["gw"], wan["dns"]
        else:
            return True, 0, 0, 0, 0

    def save_wan(self, dhcp: bool, ip: int, mask: int, gw: int, dns: int):
        wan = self.db.get("wan")
        wan["dhcp"] = dhcp
        wan["ip"] = ip
        wan["mask"] = mask
        wan["gw"] = gw
        wan["dns"] = dns
        self.save_run()

    def get_devices(self):
        devices = self.db.get("devices")
        if devices:
            devices = ((dev["id"], dev["device"]) for dev in devices)
            return devices
        else:
            return [(1, "383A")]

    def save_devices(self, devices):
        self.db["devices"] = devices
        self.save_run()

    def get_groups(self):
        groups = self.db.get("groups")
        if groups:
            groups = (
                (
                    gr["func"],
                    gr["offset"],
                    (id for id in gr["device_ids"]),
                    gr["size"],
                    ((key["offset"], key["key"], key["type"]) for key in gr["keys"]),
                )
                for gr in groups
            )
            return groups
        else:
            return [(
                4,
                19102,
                (1,2),
                8,
                (
                    (0, "ReactiveEcap L1", 13),
                    (2, "ReactiveEcap L2", 13),
                    (4, "ReactiveEcap L3", 13),
                    (6, "ReactiveEcap", 13),
                )
            )]

    def save_groups(self, groups):
        self.db["groups"] = groups
        self.save_run()
