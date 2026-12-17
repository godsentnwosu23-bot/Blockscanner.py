

import urllib.request
import json
import time

RPC_URL ="https://eth.llamarpc.com"
POLL_INTERVAL = 2

 def get_latest_block():
    payload = json.dumps({
        "jsonrpc": "2.0",
        "method": "eth_blockNumber",
        "params": [],
        "id": 1
    }).encode('utf-8')
    try:
        req = urllib.request.Request(
            RPC_URL,
            data=payload,
            timeout=30,
            headers={'Content-Type': 'application/json'}
        )
        with urllib.request.urlopen(req) as res:
            return int(json.loads(res.read())["result"], 16)
    except Exception as e:
        print(f"❌ Error: {type(e).__name__} - {str(e)}")
        return None


print("✅ Block Scanner Started")
last_block = get_latest_block()
print(f"▶ Starting from block: {last_block}")

while True:
    current_block = get_latest_block()
    if current_block and current_block > last_block:
        print(f"📦 New block: {current_block}")
        last_block = current_block
    time.sleep(POLL_INTERVAL)
          timeout=30,
            headers={'Content-Type': 'application/json'}
        )
        with urllib.request.urlopen(req) as res:
            return int(json.loads(res.read())["result"], 16)
    except Exception as e:
        print(f"❌ Error: {type(e).__name__} - {str(e)}")
        return None


print("✅ Block Scanner Started")
last_block = get_latest_block()
print(f"▶ Starting from block: {last_block}")

while True:
    current_block = get_latest_block()
    if current_block and current_block > last_block:
        print(f"📦 New block: {current_block}")
        last_block = current_block
    time.sleep(POLL_INTERVAL)
