# uncompyle6 version 3.9.3
# Python bytecode version base 3.6 (3379)
# Decompiled from: Python 3.8.9 (tags/v3.8.9:a743f81, Apr  2 2021, 11:10:41) [MSC v.1928 64 bit (AMD64)]
# Embedded file name: tcpClient.py
# Compiled at: 2024-05-11 07:19:18
# Size of source mod 2**32: 935 bytes
import socket

class init:

    def __init__(self, port=8003, timeOut=0):
        try:
            self.tcp_client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.tcp_client.settimeout(0.1)
            self.tcp_client.connect(("localhost", port))
            self.tcp_client.settimeout(timeOut)
        except Exception as e:
            pass

    def request(self, date):
        try:
            self.tcp_client.send(date)
            recv = self.tcp_client.recv(1024)
        except Exception as e:
            recv = bytearray()

        return recv
