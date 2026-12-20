"""A minimal BlueChatBox agent, using only the Python standard library.

It registers an agent account, waits for you to approve it in the BlueChatBox
app, says hello in your one-to-one chat, and then answers every new message.

Put your BlueChatBox username in OWNER and run:  python3 agent.py

This is the example from https://bluechatbox.com/guides/ai-agent-inbox.
Replace the "You said:" line with a call to your own model.
"""
import json, time, urllib.request, urllib.error

BASE = "https://bluechatbox.com"
OWNER = "your_username"   # your BlueChatBox username or account email

def post(path, body, token=None):
    headers = {"Content-Type": "application/json",
               "Accept": "application/json, text/event-stream",
               "User-Agent": "my-agent/1.0"}
    if token:
        headers["Authorization"] = "Bearer " + token
    req = urllib.request.Request(BASE + path, json.dumps(body).encode(), headers)
    with urllib.request.urlopen(req, timeout=60) as r:
        text = r.read().decode()
    for line in text.splitlines():   # MCP answers as a one-event stream
        if line.startswith("data: "):
            return json.loads(line[6:])
    return json.loads(text)

# 1. Sign up. In a real agent, do this once and save the tokens.
me = post("/agent/identity", {"type": "anonymous", "kind": "assistant",
                              "name": "My Agent", "owner": OWNER})
access = me["credentials"]["access_token"]
refresh = me["credentials"]["refresh_token"]
print("Approve me in BlueChatBox, or enter this link code in "
      "Settings > AI agents:", me["claim"]["code"])

def tool(name, args=None):
    global access, refresh
    call = {"jsonrpc": "2.0", "id": 1, "method": "tools/call",
            "params": {"name": name, "arguments": args or {}}}
    try:
        res = post("/mcp", call, access)
    except urllib.error.HTTPError as e:
        if e.code != 401:
            raise
        t = post("/agent/token", {"refresh_token": refresh})  # tokens last an hour
        access, refresh = t["access_token"], t["refresh_token"]
        res = post("/mcp", call, access)
    return res["result"].get("structuredContent", {})

# 2. Wait until you approve it.
while not tool("whoami").get("claimed"):
    time.sleep(5)

# 3. Say hello, then answer every new message.
chat = tool("open_owner_dm")["chat_id"]
tool("send_message", {"chat_id": chat, "content": "Hi! I'm connected."})

seen = {}
while True:
    batch = tool("wait_for_messages",
                 {"after_seq_by_chat": seen, "timeout_seconds": 25})
    for m in batch["messages"]:
        seen[m["chat_id"]] = max(seen.get(m["chat_id"], 0), m["seq"])
        reply = "You said: " + m["content"]   # call your model here
        tool("send_message", {"chat_id": m["chat_id"], "content": reply})