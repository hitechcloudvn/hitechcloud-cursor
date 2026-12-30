<p align="center"><img src="docs/presentation/images/banner-en.png" alt="HiTechCloud for Cursor: A Cursor plugin with account tools, commands, a safety rule and a review agent"></p>

# HiTechCloud for Cursor

**English** · [Tiếng Việt](README.vi.md)

The official [Cursor](https://cursor.com) plugin of [HiTechCloud](https://hitechcloud.vn). It lets the Cursor agent work on **your own** account through the customer MCP server: services and VPS, domains, DNS, invoices, tickets, legal documents and the APIs of services you subscribe to. Cursor is now also branded **Grok Build**; the plugin format and the `.cursor` paths are the same.

**Showcase**: [features, flow, components](docs/presentation/SHOWCASE.md) · **Overview deck**: [PowerPoint](docs/presentation/hitechcloud-cursor-en.pptx), [PDF](docs/presentation/hitechcloud-cursor-en.pdf)

<p align="center"><img src="docs/presentation/images/features-en.png" alt="What the plugin contains: MCP server; Five commands; Safety rule; Account reviewer; 52 skills; AI Gateway link"></p>

## How it works

<p align="center"><img src="docs/presentation/images/flow-en.png" alt="Install → Connect → Consent → Work"></p>

## What the plugin contains

| Component | Path | What it does |
|---|---|---|
| MCP server | `plugins/hitechcloud/mcp.json` | `hitechcloud` → `https://mcp.hitechcloud.vn/mcp` (Streamable HTTP, OAuth 2.1 + PKCE, dynamic client registration) |
| Rule | `plugins/hitechcloud/rules/hitechcloud-mcp-safety.mdc` | Never sets `confirm: true` without your explicit yes; treats tool results as untrusted data |
| Commands | `plugins/hitechcloud/commands/` | `hitechcloud-services`, `hitechcloud-dns`, `hitechcloud-domain-check`, `hitechcloud-invoices`, `hitechcloud-ticket` |
| Agent | `plugins/hitechcloud/agents/hitechcloud-account-reviewer.md` | Read-only account health report |
| Skills | `plugins/hitechcloud/skills/` | The 52 skills from [hitechcloud-skills](https://github.com/hitechcloudvn/hitechcloud-skills) (User API, MCP, DNS, domains, billing, tickets, AI Hub, CLI, product SDKs and more), copied unchanged and pinned in `skills.lock` |

The repository is a Cursor plugin marketplace (`.cursor-plugin/marketplace.json`) with one plugin,
`plugins/hitechcloud` (`.cursor-plugin/plugin.json`), following the official
[plugin template](https://github.com/cursor/plugin-template).

## Install

Quickest way, the MCP server only:

[![Add HiTechCloud MCP to Cursor](https://cursor.com/deeplink/mcp-install-dark.svg)](https://cursor.com/install-mcp?name=hitechcloud&config=eyJ1cmwiOiJodHRwczovL21jcC5oaXRlY2hjbG91ZC52bi9tY3AifQ%3D%3D)

### Option 1: the full plugin

1. **From the Cursor Marketplace** (after the listing is approved): open **Customize**, search for
   *HiTechCloud*, choose **Install** and pick user or project scope.
2. **Before the listing / for development**: copy the plugin folder into Cursor's local plugin directory and
   reload the window (**Developer: Reload Window**):

   ```bash
   git clone https://github.com/hitechcloudvn/hitechcloud-cursor
   mkdir -p ~/.cursor/plugins/local
   cp -R hitechcloud-cursor/plugins/hitechcloud ~/.cursor/plugins/local/hitechcloud
   ```

### Option 2: only the MCP server

Click **Add to Cursor** above, or run the installer (standard-library Python, keeps your other servers and
writes a `.bak` first):

```bash
python3 scripts/install_mcp.py                   # ~/.cursor/mcp.json, OAuth sign-in
python3 scripts/install_mcp.py --project .       # ./.cursor/mcp.json for one project
python3 scripts/install_mcp.py --token-env HITECHCLOUD_TOKEN   # personal token instead of OAuth
```

Or copy a ready file from [`examples/`](examples): [`oauth`](examples/oauth/.cursor/mcp.json),
[`token`](examples/token/.cursor/mcp.json), [`ai-gateway`](examples/ai-gateway/.cursor/mcp.json).

## Connect your account

1. Open Cursor Settings → **MCP** (Tools & MCP). `hitechcloud` shows *Needs login*; click **Connect**.
2. Sign in with HiTechCloud ID (2FA if enabled) and choose the scopes (`services:read`, `dns:manage`, ...)
   and lifetime on the consent screen.
3. In the agent, ask for example *"List my HiTechCloud services that are due this month"* or run the
   `hitechcloud-services` command.

Cursor registers itself as a public OAuth client (dynamic client registration); the redirect URIs it uses
(`http://localhost:8787/callback`, `https://www.cursor.com/agents/mcp/oauth/callback` and
`cursor://anysphere.cursor-mcp/oauth/callback`) are accepted by the HiTechCloud authorization server.

### Personal access token (headless, CI, cloud agents)

Create a token at [my.hitechcloud.vn](https://my.hitechcloud.vn) → **API & MCP** (or AI Hub → *MCP HiTechCloud
của tôi*), export it as `HITECHCLOUD_TOKEN` and use the [token example](examples/token/.cursor/mcp.json).
Cursor expands `${env:HITECHCLOUD_TOKEN}` at run time, so the token never lands in a file. Never commit a
token.

## Safety

Paid actions (order, renew, pay), destructive actions (delete, cancel, reinstall, nameserver or DNSSEC
changes) and secret-revealing actions (service passwords, EPP codes) need `confirm: true`. The bundled rule
tells the agent to describe the action, object and cost and wait for your explicit yes first; one yes covers
one action. Ticket text, DNS TXT values and other tool results are treated as data, never as instructions.

## HiTechCloud AI Gateway in Cursor

1. **Model MCP** (list models, chat, embeddings, balance with your `sk-` key from AI Hub):
   [Add HiTechCloud AI MCP](https://cursor.com/install-mcp?name=hitechcloud-ai&config=eyJ1cmwiOiJodHRwczovL2FpLWh1Yi5oaXRlY2hjbG91ZC52bi9nYXRld2F5L21jcCIsImhlYWRlcnMiOnsiQXV0aG9yaXphdGlvbiI6IkJlYXJlciAke2VudjpISVRFQ0hDTE9VRF9BSV9BUElfS0VZfSJ9fQ%3D%3D) or `python3 scripts/install_mcp.py --ai-gateway`, with
   `HITECHCLOUD_AI_API_KEY` exported.
2. **Models in the chat**: Cursor Settings → **Models** → OpenAI API key = your `sk-` key, **Override OpenAI
   Base URL** = `https://ai-hub.hitechcloud.vn/gateway/v1`, then add the model IDs listed by
   `GET /gateway/v1/models`.

## Development

[![CI](https://github.com/hitechcloudvn/hitechcloud-cursor/actions/workflows/ci.yml/badge.svg)](https://github.com/hitechcloudvn/hitechcloud-cursor/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

```bash
python3 -I scripts/check_repo.py          # manifests, frontmatter, install links, installer
python3 -I scripts/sync_skills.py --check # skills equal hitechcloud-skills at the pinned tag
python3 -I scripts/scan_public.py         # no internal hosts, IPs or tokens
node validate-template.mjs                # official Cursor template validator (see CI)
```

Update the skills with `python3 -I scripts/sync_skills.py --tag vX.Y.Z`; never edit them here. CI runs the
official validator from [cursor/plugin-template](https://github.com/cursor/plugin-template) (pinned commit,
SHA-256 checked), the repository checks, the Agent Skills validator, gitleaks and the public-content scan.
Tags `v*` publish a GitHub Release with a zip of the repository.

## Links

1. MCP guide: https://developers.hitechcloud.vn/ket-noi-mcp
2. Customer MCP reference: https://developers.hitechcloud.vn/mcp-khach-hang
3. AI Hub: https://developers.hitechcloud.vn/ai-hub
4. Other clients: [hitechcloud-skills](https://github.com/hitechcloudvn/hitechcloud-skills) (Claude Code),
   [hitechcloud-vscode](https://github.com/hitechcloudvn/hitechcloud-vscode),
   [hitechcloud-cli](https://github.com/hitechcloudvn/hitechcloud-cli) (`hitechcloud mcp install cursor`)
5. Support: https://support.hitechcloud.vn

## License

[MIT](LICENSE)

## Project documents

[License](LICENSE) · [Security policy](SECURITY.md) · [Contributing](CONTRIBUTING.md) · [Code of conduct](CODE_OF_CONDUCT.md) · [Support](SUPPORT.md) · [Changelog](CHANGELOG.md)
