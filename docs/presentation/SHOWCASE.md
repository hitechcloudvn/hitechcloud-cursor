<p align="center"><img src="images/banner-en.png" alt="HiTechCloud for Cursor"></p>

# HiTechCloud for Cursor: showcase

**English** · [Tiếng Việt](SHOWCASE.vi.md) · [Back to README](../../README.md)

A Cursor plugin with account tools, commands, a safety rule and a review agent.

Download: [PowerPoint](hitechcloud-cursor-en.pptx) · [PDF](hitechcloud-cursor-en.pdf)

## Infrastructure questions while you code

| Before | With this project |
| --- | --- |
| Leave the editor to look up a DNS record | Ask the agent or run a hitechcloud command |
| The agent might apply a change too early | A rule makes it describe the change and wait |
| Overwrite mcp.json and lose other servers | The installer keeps your servers and writes a .bak |

## What the plugin contains

<img src="images/features-en.png" alt="MCP server; Five commands; Safety rule; Account reviewer; 52 skills; AI Gateway link">

## Connecting your account

<img src="images/flow-en.png" alt="Install → Connect → Consent → Work">

## What is in the repository

| Part | What it does |
| --- | --- |
| plugins/hitechcloud | The plugin: mcp.json, rule, commands, agent and skills |
| .cursor-plugin/marketplace.json | Makes the repository a Cursor plugin marketplace |
| scripts/install_mcp.py | Adds only the MCP server, globally or per project |
| examples/ | Ready mcp.json files: OAuth, token and AI Gateway |

## Pick one way to install

1. Click Add to Cursor for the MCP server only
2. Or copy the plugin folder and reload the window
3. Connect hitechcloud in the MCP settings
4. Ask for the services due this month

```bash
git clone https://github.com/hitechcloudvn/hitechcloud-cursor
mkdir -p ~/.cursor/plugins/local
cp -R hitechcloud-cursor/plugins/hitechcloud \
  ~/.cursor/plugins/local/hitechcloud

# only the MCP server
cd hitechcloud-cursor
python3 scripts/install_mcp.py
python3 scripts/install_mcp.py --project .
```

## Good to know

- **Marketplace listing pending.** Until it is approved, install from the local plugin folder
- **Tokens stay in the environment.** Cursor reads HITECHCLOUD_TOKEN at run time; never write a token into a file you commit
- **One yes covers one action.** The agent has to ask again for the next paid or destructive step

## Deck preview

[<img src="images/deck-en.png" alt="Deck preview">](hitechcloud-cursor-en.pdf)
