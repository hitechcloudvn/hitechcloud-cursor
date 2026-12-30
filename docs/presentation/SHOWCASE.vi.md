<p align="center"><img src="images/banner-vi.png" alt="HiTechCloud cho Cursor"></p>

# Showcase: HiTechCloud cho Cursor

[English](SHOWCASE.md) · **Tiếng Việt** · [Về README](../../README.vi.md)

Plugin Cursor có công cụ tài khoản, lệnh, quy tắc an toàn và agent rà soát.

Tải về: [PowerPoint](hitechcloud-cursor-vi.pptx) · [PDF](hitechcloud-cursor-vi.pdf)

## Hỏi việc hạ tầng khi đang viết mã

| Trước đây | Với dự án này |
| --- | --- |
| Rời trình soạn thảo để tra bản ghi DNS | Hỏi agent hoặc chạy một lệnh hitechcloud |
| Agent có thể áp dụng thay đổi quá sớm | Rule buộc agent mô tả thay đổi rồi chờ |
| Ghi đè mcp.json làm mất máy chủ khác | Trình cài giữ máy chủ cũ và tạo tệp .bak |

## Plugin gồm những gì

<img src="images/features-vi.png" alt="Máy chủ MCP; Năm lệnh; Quy tắc an toàn; Agent rà soát; 52 skill; Liên kết AI Gateway">

## Kết nối tài khoản

<img src="images/flow-vi.png" alt="Cài đặt → Kết nối → Chấp thuận → Sử dụng">

## Trong repo có gì

| Thành phần | Nhiệm vụ |
| --- | --- |
| plugins/hitechcloud | Plugin: mcp.json, rule, lệnh, agent và skill |
| .cursor-plugin/marketplace.json | Biến repo thành marketplace plugin của Cursor |
| scripts/install_mcp.py | Chỉ thêm máy chủ MCP, toàn cục hoặc theo dự án |
| examples/ | Tệp mcp.json sẵn: OAuth, token và AI Gateway |

## Chọn một cách cài

1. Bấm Add to Cursor nếu chỉ cần máy chủ MCP
2. Hoặc chép thư mục plugin rồi tải lại cửa sổ
3. Bấm Connect ở mục hitechcloud trong phần MCP
4. Hỏi dịch vụ nào đến hạn trong tháng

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

## Điều cần biết

- **Chưa có trên marketplace.** Trong lúc chờ duyệt, cài từ thư mục plugin cục bộ
- **Token nằm trong biến môi trường.** Cursor đọc HITECHCLOUD_TOKEN lúc chạy; đừng ghi token vào tệp sẽ commit
- **Mỗi lần đồng ý cho một việc.** Bước tốn tiền hoặc phá huỷ tiếp theo phải hỏi lại

## Xem trước bài giới thiệu

[<img src="images/deck-vi.png" alt="Xem trước bài giới thiệu">](hitechcloud-cursor-vi.pdf)
