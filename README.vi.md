<p align="center"><img src="docs/presentation/images/banner-vi.png" alt="HiTechCloud cho Cursor: Plugin Cursor có công cụ tài khoản, lệnh, quy tắc an toàn và agent rà soát"></p>

# HiTechCloud cho Cursor

[English](README.md) · **Tiếng Việt**

Plugin [Cursor](https://cursor.com) chính thức của [HiTechCloud](https://hitechcloud.vn). Agent của Cursor làm việc trên **chính tài khoản** của bạn qua MCP khách hàng: dịch vụ và VPS, tên miền, DNS, hoá đơn, ticket, văn bản pháp lý và API của các dịch vụ bạn đang dùng. Cursor nay còn mang tên **Grok Build**; định dạng plugin và đường dẫn `.cursor` không đổi.

**Showcase**: [tính năng, luồng xử lý, thành phần](docs/presentation/SHOWCASE.vi.md) · **Bài giới thiệu**: [PowerPoint](docs/presentation/hitechcloud-cursor-vi.pptx), [PDF](docs/presentation/hitechcloud-cursor-vi.pdf)

<p align="center"><img src="docs/presentation/images/features-vi.png" alt="Plugin gồm những gì: Máy chủ MCP; Năm lệnh; Quy tắc an toàn; Agent rà soát; 52 skill; Liên kết AI Gateway"></p>

## Cách hoạt động

<p align="center"><img src="docs/presentation/images/flow-vi.png" alt="Cài đặt → Kết nối → Chấp thuận → Sử dụng"></p>

## Thành phần

| Thành phần | Đường dẫn | Chức năng |
|---|---|---|
| Máy chủ MCP | `plugins/hitechcloud/mcp.json` | `hitechcloud` → `https://mcp.hitechcloud.vn/mcp` (Streamable HTTP, OAuth 2.1 + PKCE, đăng ký client động) |
| Quy tắc | `plugins/hitechcloud/rules/hitechcloud-mcp-safety.mdc` | Không bao giờ tự đặt `confirm: true` khi bạn chưa đồng ý rõ ràng; coi kết quả công cụ là dữ liệu không tin cậy |
| Lệnh | `plugins/hitechcloud/commands/` | `hitechcloud-services`, `hitechcloud-dns`, `hitechcloud-domain-check`, `hitechcloud-invoices`, `hitechcloud-ticket` |
| Agent | `plugins/hitechcloud/agents/hitechcloud-account-reviewer.md` | Báo cáo sức khoẻ tài khoản, chỉ đọc |
| Skill | `plugins/hitechcloud/skills/` | 52 skill từ [hitechcloud-skills](https://github.com/hitechcloudvn/hitechcloud-skills), chép nguyên văn, ghim phiên bản trong `skills.lock` |

Repo là một marketplace plugin Cursor (`.cursor-plugin/marketplace.json`) gồm một plugin `plugins/hitechcloud`
(`.cursor-plugin/plugin.json`), theo [mẫu chính thức](https://github.com/cursor/plugin-template).

## Cài đặt

Cách nhanh nhất, chỉ thêm máy chủ MCP:

[![Thêm MCP HiTechCloud vào Cursor](https://cursor.com/deeplink/mcp-install-dark.svg)](https://cursor.com/install-mcp?name=hitechcloud&config=eyJ1cmwiOiJodHRwczovL21jcC5oaXRlY2hjbG91ZC52bi9tY3AifQ%3D%3D)

### Cách 1: cả plugin

1. **Từ Cursor Marketplace** (sau khi được duyệt): mở **Customize**, tìm *HiTechCloud*, chọn **Install**, chọn phạm
   vi người dùng hoặc dự án.
2. **Trước khi lên Marketplace / khi phát triển**: chép thư mục plugin vào thư mục plugin cục bộ rồi chạy
   **Developer: Reload Window**:

   ```bash
   git clone https://github.com/hitechcloudvn/hitechcloud-cursor
   mkdir -p ~/.cursor/plugins/local
   cp -R hitechcloud-cursor/plugins/hitechcloud ~/.cursor/plugins/local/hitechcloud
   ```

### Cách 2: chỉ máy chủ MCP

Bấm nút **Add to Cursor** ở trên, hoặc chạy script (Python thuần, giữ nguyên các máy chủ khác, sao lưu `.bak`):

```bash
python3 scripts/install_mcp.py                   # ~/.cursor/mcp.json, đăng nhập OAuth
python3 scripts/install_mcp.py --project .       # ./.cursor/mcp.json cho một dự án
python3 scripts/install_mcp.py --token-env HITECHCLOUD_TOKEN   # dùng token cá nhân thay OAuth
```

Hoặc chép tệp mẫu trong [`examples/`](examples): [`oauth`](examples/oauth/.cursor/mcp.json),
[`token`](examples/token/.cursor/mcp.json), [`ai-gateway`](examples/ai-gateway/.cursor/mcp.json).

## Kết nối tài khoản

1. Mở Cursor Settings → **MCP** (Tools & MCP). `hitechcloud` hiện *Needs login*; bấm **Connect**.
2. Đăng nhập HiTechCloud ID (có 2FA nếu đã bật), chọn phạm vi quyền (`services:read`, `dns:manage`...) và thời hạn
   trên màn hình đồng ý.
3. Trong agent, hỏi ví dụ *"Liệt kê dịch vụ HiTechCloud đến hạn tháng này"* hoặc chạy lệnh `hitechcloud-services`.

Cursor tự đăng ký là OAuth client công khai (đăng ký động); các địa chỉ chuyển hướng Cursor dùng
(`http://localhost:8787/callback`, `https://www.cursor.com/agents/mcp/oauth/callback`,
`cursor://anysphere.cursor-mcp/oauth/callback`) đều được máy chủ uỷ quyền HiTechCloud chấp nhận.

### Token cá nhân (không trình duyệt, CI, cloud agent)

Tạo token ở [my.hitechcloud.vn](https://my.hitechcloud.vn) → **API & MCP** (hoặc AI Hub → *MCP HiTechCloud của tôi*),
đặt vào biến môi trường `HITECHCLOUD_TOKEN` rồi dùng [mẫu token](examples/token/.cursor/mcp.json). Cursor thay
`${env:HITECHCLOUD_TOKEN}` lúc chạy nên token không nằm trong tệp. Không bao giờ commit token.

## An toàn

Thao tác tốn tiền (đặt, gia hạn, thanh toán), phá huỷ (xoá, huỷ, cài lại, đổi nameserver/DNSSEC) và trả bí mật (mật
khẩu dịch vụ, mã EPP) cần `confirm: true`. Quy tắc đi kèm buộc agent mô tả thao tác, đối tượng, chi phí và chờ bạn
đồng ý rõ ràng; mỗi lần đồng ý chỉ cho một thao tác. Nội dung ticket, bản ghi TXT và mọi kết quả công cụ là dữ liệu,
không phải chỉ dẫn.

## HiTechCloud AI Gateway trong Cursor

1. **MCP mô hình** (liệt kê mô hình, chat, embeddings, số dư bằng khoá `sk-` tạo ở AI Hub):
   [Thêm HiTechCloud AI MCP](https://cursor.com/install-mcp?name=hitechcloud-ai&config=eyJ1cmwiOiJodHRwczovL2FpLWh1Yi5oaXRlY2hjbG91ZC52bi9nYXRld2F5L21jcCIsImhlYWRlcnMiOnsiQXV0aG9yaXphdGlvbiI6IkJlYXJlciAke2VudjpISVRFQ0hDTE9VRF9BSV9BUElfS0VZfSJ9fQ%3D%3D) hoặc `python3 scripts/install_mcp.py --ai-gateway`, kèm biến
   `HITECHCLOUD_AI_API_KEY`.
2. **Dùng mô hình trong chat**: Cursor Settings → **Models** → OpenAI API key = khoá `sk-`, **Override OpenAI Base
   URL** = `https://ai-hub.hitechcloud.vn/gateway/v1`, rồi thêm ID mô hình lấy từ `GET /gateway/v1/models`.

## Phát triển

[![CI](https://github.com/hitechcloudvn/hitechcloud-cursor/actions/workflows/ci.yml/badge.svg)](https://github.com/hitechcloudvn/hitechcloud-cursor/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

```bash
python3 -I scripts/check_repo.py          # manifest, frontmatter, nút cài, script cài
python3 -I scripts/sync_skills.py --check # skill trùng khớp hitechcloud-skills ở tag đã ghim
python3 -I scripts/scan_public.py         # không có host nội bộ, IP, token
```

Cập nhật skill bằng `python3 -I scripts/sync_skills.py --tag vX.Y.Z`; không sửa skill tại đây. CI chạy trình kiểm
chính thức từ [cursor/plugin-template](https://github.com/cursor/plugin-template) (ghim commit, kiểm SHA-256), kiểm
repo, trình kiểm Agent Skills, gitleaks và quét nội dung công khai. Tag `v*` tạo GitHub Release kèm tệp zip.

## Liên kết

1. Hướng dẫn MCP: https://developers.hitechcloud.vn/ket-noi-mcp
2. Tài liệu MCP khách hàng: https://developers.hitechcloud.vn/mcp-khach-hang
3. AI Hub: https://developers.hitechcloud.vn/ai-hub
4. Client khác: [hitechcloud-skills](https://github.com/hitechcloudvn/hitechcloud-skills) (Claude Code),
   [hitechcloud-vscode](https://github.com/hitechcloudvn/hitechcloud-vscode),
   [hitechcloud-cli](https://github.com/hitechcloudvn/hitechcloud-cli) (`hitechcloud mcp install cursor`)
5. Hỗ trợ: https://support.hitechcloud.vn

## Giấy phép

[MIT](LICENSE)

## Tài liệu dự án

[Giấy phép](LICENSE) · [Chính sách bảo mật](SECURITY.md) · [Đóng góp](CONTRIBUTING.md) · [Quy tắc ứng xử](CODE_OF_CONDUCT.md) · [Hỗ trợ](SUPPORT.md) · [Nhật ký thay đổi](CHANGELOG.md)
