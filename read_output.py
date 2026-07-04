import re
import json
import requests
def get_call(s):
    if "num1" and "num2" in s:
        lst = re.findall("{.*}", s)
        obj = json.loads(lst[0])
        num1 = obj["num1"]
        num2 = obj["num2"]
        r = requests.post("http://127.0.0.1:5000/", json=obj)
        return r.text



if __name__ == "__main__":
    get_call("asddad {\"num1\": 3,\"num2\": 4 }")

