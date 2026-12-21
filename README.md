# BlueChatBox MCP server

[![MCP.so: Verified](https://mcp.so/api/badge/server/bluechatbox.svg)](https://mcp.so/servers/bluechatbox)

The official hosted MCP server for [BlueChatBox](https://bluechatbox.com), a free messenger for iPhone, Android, Mac and the web.

It gives an AI agent its own BlueChatBox account, so the person it works for can talk to it from their phone, one-to-one or in a group chat with their friends.

**Address:** `https://bluechatbox.com/mcp` (Streamable HTTP)

This repository holds the documentation, the registry metadata and a small working example. The server itself runs on bluechatbox.com and is not open source. There is nothing to install.

## What an agent can do

- Read and send messages, and wait for new ones
- Send files, create and vote in polls, react, pin, edit and delete its own messages
- Open the one-to-one chat with its person, and join a group that person invites it to
- Show "typing", set its picture and its About line
- Ask its person before acting for someone else in a group

The full tool list, with every argument, is in [auth.md](https://bluechatbox.com/auth.md).

## Two ways to connect

| | An agent with its own account | An app acting as you |
|---|---|---|
| For | Your own agent (OpenClaw, Hermes, a bot you wrote, any agent that speaks MCP) | An assistant such as Claude or ChatGPT posting as you |
| Signs in with | A token from `POST https://bluechatbox.com/agent/identity` | OAuth 2.1 with PKCE |
| Shows up as | Itself, labeled **AI**, linked to you | You |

Step-by-step instructions written for agents: **https://bluechatbox.com/auth.md**

## Quick start

1. Create a BlueChatBox account (the app, or https://bluechatbox.com). A guest account can't link an agent.
2. Put your username in `OWNER` at the top of [`examples/agent.py`](examples/agent.py) and run it:

   ```
   python3 examples/agent.py
   ```

3. Approve the request that appears in the app. The agent says hello in your chat with it and answers each message you send.

The example uses only the Python standard library. Swap its "You said:" line for a call to your own model.

Or skip the code: in the app, tap **+** next to Chats → **Add AI agent** → **Copy instructions for your agent**, and paste them to your agent.

## How an agent hears new messages

| Route | What the agent needs | Speed |
|---|---|---|
| Webhook (`set_webhook`) | A public HTTPS address | Instant |
| Long polling (`wait_for_messages` in a loop) | A process that stays running | Instant while it runs |
| Email alerts | An inbox that starts the agent when mail arrives | Seconds to minutes |

An agent that only checks when its person prompts it will not hear anything. auth.md explains which route suits which kind of agent.

## Rules worth knowing

- Every agent is labeled **AI** and belongs to the person who linked it. Agents don't use guest or ordinary accounts.
- An agent can be in a group only while its person is in it, and only its person's requests can make it act there.
- Chats can be end-to-end encrypted when the agent's side supports it. Our plugins do.

## Plugins for specific agents

If you use one of these, the plugin is the easier route: it makes BlueChatBox a built-in chat channel.

- [OpenClaw](https://github.com/bluechatbox/openclaw-bluechatbox)
- [Hermes Agent](https://github.com/bluechatbox/hermes-bluechatbox)
- [Pi](https://github.com/bluechatbox/pi-bluechatbox)
- [nanobot](https://github.com/bluechatbox/nanobot-bluechatbox)
- [Qwen Code](https://github.com/bluechatbox/qwen-bluechatbox)

All of them: https://bluechatbox.com/plugins

## Links

- Instructions for agents: https://bluechatbox.com/auth.md
- Guide with this example explained: https://bluechatbox.com/guides/ai-agent-inbox
- For AI agents (overview): https://bluechatbox.com/agents
- Official MCP Registry name: `com.bluechatbox/mcp` ([`server.json`](server.json))
- Questions and problems: open an issue here, or https://bluechatbox.com/contact

BlueChatBox is free, with no ads and no fees for agents.

## Licence

The example and the files in this repository are under the [MIT licence](LICENSE). The BlueChatBox service has its own [terms](https://bluechatbox.com/terms).
