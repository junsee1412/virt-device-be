import struct
import os


def random_float() -> float:
    return struct.unpack("!f", struct.pack("!I", int.from_bytes(os.urandom(4), "big")))[
        0
    ]


def float_to_int_bitwise(float_value):
    return struct.unpack("!I", struct.pack("!f", float_value))[0]


def int_to_float_bitwise(integer_value):
    return struct.unpack("!f", struct.pack("!I", integer_value))[0]


def int_to_two_uint16(value):
    low_16_bits = value & 0xFFFF
    high_16_bits = (value >> 16) & 0xFFFF
    return low_16_bits, high_16_bits


class IPAddress:
    def __init__(self, ip: int = 0) -> bool:
        self.ip_int = ip
        self.ip_list = self.__int_to_list()

    def __int_to_list(self):
        low_8_0 = self.ip_int & 0xFF
        low_8_1 = (self.ip_int >> 8) & 0xFF
        low_8_2 = (self.ip_int >> 16) & 0xFF
        low_8_3 = (self.ip_int >> 24) & 0xFF
        return low_8_0, low_8_1, low_8_2, low_8_3

    def __list_to_int(self):
        ip_int = (
            (self.ip_list[3] << 24)
            | (self.ip_list[2] << 16)
            | (self.ip_list[1] << 8)
            | self.ip_list[0]
        )
        print(ip_int)
        return ip_int

    def from_string(self, str_ip: str):
        ipstr = str_ip.split(".")
        ip_list = []
        for ipp in ipstr:
            try:
                ipp = int(ipp)
                tmp_class = ipp if ipp >= 0 and ipp <= 255 else None
                if tmp_class is None:
                    break
                ip_list.append(tmp_class)
            except:
                break
        if len(ip_list) == 4:
            self.ip_list = tuple(ip_list)
            self.ip_int = self.__list_to_int()
            return True
        return False

    def as_string(self):
        return ".".join([str(i) for i in self.ip_list])

    def as_int(self):
        return self.ip_int
