# Agent Hub

Trang web tĩnh để học viên xem, tìm và mở nhanh các agent / command / skill / rule / reference
của **ba bộ**:

1. [AI-Agent-Master](https://github.com/fdhhhdjd/AI-Agent-Master)
2. [AI-Agent-Security-DevOps](https://github.com/fdhhhdjd/AI-Agent-Security-DevOps)
3. [MCP-STARTER-KIT](https://github.com/fdhhhdjd/MCP-STARTER-KIT) — bộ để tự xây MCP server

## Mở
Mở thẳng `agent-hub/index.html` bằng trình duyệt (không cần server). Cần mạng để tải font + icon
(Lucide) và hình nhân vật (DiceBear); mất mạng thì hình rơi về icon.

## Tính năng
- Lọc theo **bộ** (Master / Security & DevOps / Xây MCP riêng), theo **loại**, theo **chủ đề**, và ô tìm kiếm.
- Mỗi thẻ: hình nhân vật, tên, **mô tả đơn giản** (dùng để làm gì), nhãn loại + chủ đề.
- **Song ngữ VI/EN** — nút góc trên phải; mô tả đơn giản của bộ Master có cả 2 thứ tiếng.
- Bấm thẻ mở bảng chi tiết: dùng để làm gì, cách dùng (copy lệnh), mục lục, nội dung đầy đủ.
- **Không tải file** — mọi nút mở thẳng file gốc trên GitHub (nút ↗ trên thẻ, "Mở trên GitHub"
  trong bảng, và mỗi đường dẫn file đều là link). Chế độ sáng/tối.

## Quy trình theo từng đợt (`#process`)
Mục "Quy trình làm theo từng đợt": tab Dự án / MCP / RAG → chọn đợt (chặng) → các bước (link thẳng tới
bước trong file quy trình trên GitHub), bộ skill/command/agent cho đợt đó (bấm mở thẻ), nút copy prompt
khởi động cả đợt. Link thẳng: `#process-project`, `#process-mcp`, `#process-rag`.

Tab khoá **Khám dự án**, **Lượng tử**, **Dịch ngược**: chỉ hiện tên, 1 câu giới thiệu và nút xem gói học
(`LOCKED_PROCS` trong `index.html`). Nội dung các quy trình này chỉ có trên LMS, không đưa vào `processes.js`.

File quy trình đầy đủ nằm trong các bộ: `AI-Agent-Master/processes/` (Dự án, RAG) và
`MCP-STARTER-KIT/processes/` (MCP). Nguồn là bảng `dev_process` của LMS; sau khi sửa quy trình trên LMS:
```bash
python3 build_processes.py <thư-mục-chứa-json-xuất-từ-dev_process>
```
Sinh lại `processes.js` (chỉ khung chặng/bước + skill, không nhúng nội dung). Bộ skill từng đợt chọn tay
trong `CURATED` của `build_processes.py`, cộng thêm skill được nhắc trong nội dung. Mỗi đợt hiện tối đa 13 mục.
Rule chỉ hiện ở đợt khi được ghi trong `CURATED` (vd `rule:design-system-first` ở đợt 2 và 3 của Dự án:
design system trước, code sau).

## Cập nhật sau khi sửa nội dung 2 repo
```bash
python3 agent-hub/build.py
```
Sinh lại `data.js`. Mô tả thẻ lấy tự động từ chính file `.md`; riêng bộ Master có bản mô tả
đơn giản VI/EN viết tay trong `overrides.json`.

## Bảo vệ nội dung (chống sao chép)
Trang **KHÔNG nhúng nội dung** đầy đủ của các file — `data.js` chỉ chứa tiêu đề, mô tả ngắn,
nhãn, đường dẫn + link GitHub. Toàn bộ playbook/nội dung thật nằm trong **repo riêng tư**
(AI-Agent-Master, AI-Agent-Security-DevOps là Private) nên người ngoài quét trang cũng chỉ lấy
được phần giới thiệu, không lấy được nội dung để dựng lại. MCP Starter Kit là Public nên nội
dung của nó vốn đã công khai trên GitHub.

Chỉ **sơ đồ khối tổng quan** (Mermaid + ASCII có khung vẽ, tối đa 2/mục) được nhúng làm
teaser — KHÔNG nhúng prose/step/code/metadata tác giả gốc. `build.py::extract_flows` chỉ giữ
khối có ≥3 dòng nét vẽ (loại bỏ các đoạn liệt kê từng bước).

## Cấu trúc
| File | Vai trò |
|---|---|
| `index.html` | Giao diện (song ngữ, lọc, tìm, xem, link GitHub) |
| `build.py` | Quét 2 bộ → `data.js` (nhúng nội dung + link GitHub) |
| `overrides.json` | Mô tả "dùng để làm gì" đơn giản VI/EN cho bộ Master |
| `data.js` | Dữ liệu sinh tự động — không sửa tay |
| `build_processes.py` → `processes.js` | Mục Quy trình theo từng đợt (sinh tự động) |

> Đường dẫn 2 bộ ngoài đọc trong `build.py`: `SECOPS = ../AI-Agent-Devops`,
> `MCP = ~/Documents/LMS/mcp-starter-kit`. Nếu clone ở nơi khác, sửa 2 biến này.
