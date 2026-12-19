<p align="center"><img src="media/hero.jpg" width="720" alt="Trò chơi gieo quẻ Kinh Dịch cho trợ lý AI của bạn."></p>

<h1 align="center">六爻 Oracle</h1>

<p align="center">
  <a href="../README.md">English</a> ·
  <a href="README.zh-TW.md">繁體中文</a> ·
  <a href="README.zh-CN.md">简体中文</a> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a> ·
  <a href="README.es.md">Español</a> ·
  <a href="README.fr.md">Français</a> ·
  <a href="README.de.md">Deutsch</a> ·
  <a href="README.pt-BR.md">Português (Brasil)</a> ·
  <b>Tiếng Việt</b>
</p>

<p align="center"><b>Trò chơi gieo quẻ Kinh Dịch cho trợ lý AI của bạn.</b></p>

<p align="center">Đặt câu hỏi, gieo ba đồng xu và cùng đọc quẻ.</p>

<p align="center">
  <a href="#quick-start">Bắt đầu nhanh</a> ·
  <a href="../SKILL.md">Skill</a> ·
  <a href="#muse">Trên Muse</a> ·
  <a href="#privacy">Quyền riêng tư</a> ·
  <a href="../LICENSE">MIT-0</a>
</p>

<p align="center"><a href="media/demo.mp4"><img src="media/demo.gif" width="720" alt="Xem thử"></a></p>

<p align="center"><sub>Giao diện minh họa. Trợ lý sẽ tự thiết kế dựa trên SKILL.md.</sub></p>

六爻 Oracle là một agent skill: cài một lần rồi chỉ cần nói bạn muốn gieo quẻ. Trợ lý dẫn trò chơi bằng cửa sổ ứng dụng, thẻ hoặc văn bản, bằng ngôn ngữ của bạn. Có đủ 64 quái từ, 384 hào từ và 用九/用六. Không cần tài khoản, máy chủ hay khóa API.

## Vì sao chọn 六爻 Oracle?

- **Không cần cài ứng dụng.** Chạy trong mọi cuộc trò chuyện với trợ lý có thể nạp skill: Claude, ChatGPT, Grok, Muse, Claude Code, Codex, Cursor và hơn nữa.
- **Phía chúng tôi không có máy chủ, tài khoản hay AI.** Một script nhỏ chỉ dùng thư viện chuẩn gieo đồng xu; trợ lý của bạn lo trò chuyện, giao diện và dịch thuật.
- **Trung thành với kinh điển.** Đủ 64 quẻ từ, 384 hào từ và 用九/用六, quy tắc Chu Hy cho hào động, và mỗi câu hỏi chỉ gieo một lần (一事不二占).

<a id="quick-start"></a>
## Cài đặt

| App | Cách làm |
|---|---|
| Claude | Tải zip từ Releases rồi vào Customize > Skills > + > Upload a skill (bật chạy mã) |
| ChatGPT | Skills > Create > Upload from your computer (gói Business, Enterprise, Edu và tương tự) |
| Grok | Skills > nhập tệp zip |
| Muse | Dán một tin nhắn: [các bước bên dưới](#muse) |
| Claude Code, Codex, Cursor và các công cụ khác | `npx skills add ketherchau/liuyao-oracle` |

Menu của ứng dụng có thể thay đổi. Các bước cho Claude theo tài liệu của Anthropic; chúng tôi chưa tự thử các ứng dụng khác.

Hoặc dán đoạn này một lần:

```text
Install the 六爻 oracle skill from https://github.com/ketherchau/liuyao-oracle, create a space for it if you can, then start a game.
```

Sau đó nói: **“Chơi gieo quẻ 六爻”**

<a id="muse"></a>
## Dùng trên Muse

[Muse](https://muse.ai) là trợ lý AI cá nhân của Meta. Muse có thể cài skill từ liên kết GitHub và tạo một **không gian**, tức ứng dụng nhỏ trong Muse. Bạn không phải cài gì bằng tay.

### 1. Cài skill

Mở Muse và gửi:

```text
Review and install this skill, and create its interactive space: https://github.com/ketherchau/liuyao-oracle
```

1. **Xem xét trước:** tin nhắn yêu cầu Muse giải thích skill làm gì và chạy gì trước khi cài.
2. **Cài và thử:** script chỉ dùng thư viện chuẩn của Python. Bạn có thể nhờ Muse chạy `python3 scripts/cast.py --test`.
3. **Cần bạn đồng ý trước khi tạo không gian:** chỉ tạo khi bạn yêu cầu hoặc đồng ý. Bạn cũng có thể chơi trong khung chat trước.

Hoặc từng bước:

```text
Review this skill first: https://github.com/ketherchau/liuyao-oracle
Install it.
Create a space for the 六爻 oracle.
```

### 2. Bắt đầu chơi

- “Chơi gieo quẻ 六爻”
- “Tôi có nên nhận việc mới?”
- “Kết quả tôi gieo: 7 8 9 7 8 6”

### 3. Không gian

Muse tự thiết kế theo đặc tả trong `SKILL.md`: câu hỏi, sáu lần gieo xu, quẻ và lời giải.

- Cài lại hay cập nhật nên dùng lại không gian đang có. Muốn gỡ, hãy nhờ Muse xóa; skill vẫn dùng được trong chat.
- Để kiểm tra, nhờ Muse chạy các trường hợp đối chiếu trong `SKILL.md` trên không gian; kết quả phải khớp `cast.py`.

### Khi có trục trặc

- **Muse không tìm thấy skill:** dán lại liên kết GitHub và nói “cài skill này”.
- **Không gian hiện hào hoặc lời khác với script:** yêu cầu dựng lại đúng theo `SKILL.md`.

## Bạn có thể hỏi gì

| Bạn nói | Bạn nhận được |
|---|---|
| “Chơi gieo quẻ 六爻” | Trò chơi dẫn từ câu hỏi đến lời giải |
| “Tôi có nên nhận việc mới?” | Một quẻ và các hào cần đọc |
| “Kết quả tôi gieo: 7 8 9 7 8 6” | Luận giải từ chính lần gieo của bạn |
| “Hiển thị bằng ảnh” | Thẻ quẻ để lưu hoặc chia sẻ |

## Bốn cách chơi

| Cách | Phù hợp với | Dùng gì |
|---|---|---|
| **Ứng dụng hoặc không gian** | Trợ lý có artifact, canvas hoặc ứng dụng tích hợp | `SKILL.md` |
| **Thẻ trong khung chat** | Mọi khung chat | `SKILL.md` |
| **Ảnh hoặc trang** | Trợ lý chạy được mã và chia sẻ tệp | `cast.py --svg` |
| **Terminal** | Trợ lý lập trình và script | `python3 scripts/cast.py` |

## Cách hoạt động

1. Bạn nghĩ về câu hỏi của mình.
2. Ba đồng xu được gieo sáu lần, dựng quẻ từ hào dưới lên.
3. Hào động tạo ra quẻ biến, và quy tắc của Chu Hy chọn lời cần đọc.
4. Trợ lý giải thích theo câu hỏi của bạn.

## Ngôn ngữ

Skill yêu cầu trợ lý trả lời bằng ngôn ngữ của bạn, giữ nguyên văn chữ Hán kèm bản dịch.

## Phát triển

```bash
python3 scripts/cast.py --test
```

<a id="privacy"></a>
## Quyền riêng tư và giới hạn

Script không dùng mạng. Nhà cung cấp trợ lý vẫn thấy cuộc trò chuyện như thường lệ.

**Để suy ngẫm và giải trí, không phải tư vấn y tế, pháp lý hay tài chính.**

## Giấy phép

[MIT-0](../LICENSE)

---

<p align="center"><sub>Banner làm bằng <a href="https://gemini.google.com/">Gemini</a>, video làm bằng <a href="https://github.com/heygen-com/hyperframes">HyperFrames</a>.</sub></p>
