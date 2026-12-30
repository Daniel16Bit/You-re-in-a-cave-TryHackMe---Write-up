#!/usr/bin/env python3
# arrumar.py: cole o Base64, recebe a linha pronta para o nc / paste the Base64, get the line ready for nc
b64 = input("Base64: ").strip()
enc = b64.replace("+", "%2B").replace("/", "%2F").replace("=", "%3D")
print("action.php?<xml>" + enc + "</xml>")