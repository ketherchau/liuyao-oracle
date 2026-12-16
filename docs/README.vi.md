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

<p align="center">
  <img src="https://img.shields.io/badge/Agent%20Skill-SKILL.md-d9a441" alt="Agent Skill">
  <img src="https://img.shields.io/badge/hexagrams-64-c8442f" alt="64 hexagrams">
  <img src="https://img.shields.io/badge/app%20buttons-10%20languages-blue" alt="app buttons in 10 languages">
  <img src="https://img.shields.io/badge/python-standard%20library-brightgreen" alt="Python standard library only">
  <a href="../LICENSE"><img src="https://img.shields.io/badge/license-MIT--0-lightgrey" alt="MIT-0 license"></a>
</p>

<p align="center"><b>Trò chơi gieo quẻ Kinh Dịch cho trợ lý AI của bạn.</b></p>

<p align="center">Đặt câu hỏi, gieo ba đồng xu và cùng đọc quẻ.</p>

<p align="center"><img src="media/hero.jpg" width="800" alt="Trò chơi gieo quẻ Kinh Dịch cho trợ lý AI của bạn."></p>

六爻 Oracle là một agent skill: cài một lần rồi chỉ cần nói bạn muốn gieo quẻ. Trợ lý dẫn trò chơi bằng cửa sổ ứng dụng, thẻ hoặc văn bản, bằng ngôn ngữ của bạn. Có đủ 64 quái từ, 384 hào từ và 用九/用六. Không cần tài khoản, máy chủ hay khóa API.

## Bốn cách chơi

| Cách | Phù hợp với | Dùng gì |
|---|---|---|
| **Ứng dụng hoặc không gian** | Trợ lý có artifact, canvas hoặc ứng dụng tích hợp | `assets/oracle-app.html` |
| **Thẻ trong khung chat** | Mọi khung chat | `SKILL.md` |
| **Ảnh hoặc trang** | Trợ lý chạy được mã và chia sẻ tệp | `cast.py --html` / `--svg` |
| **Terminal** | Trợ lý lập trình và script | `python3 scripts/cast.py` |

## Xem thử

<p align="center"><a href="media/demo.mp4"><img src="media/demo.gif" width="800" alt="Xem thử"></a></p>

Bấm vào ảnh động để xem video.

## Bạn có thể hỏi gì

| Bạn nói | Bạn nhận được |
|---|---|
| “Chơi gieo quẻ 六爻” | Trò chơi dẫn từ câu hỏi đến lời giải |
| “Tôi có nên nhận việc mới?” | Một quẻ và các hào cần đọc |
| “Kết quả tôi gieo: 7 8 9 7 8 6” | Luận giải từ chính lần gieo của bạn |
| “Hiển thị bằng ảnh” | Thẻ quẻ để lưu hoặc chia sẻ |

## Cài đặt

| App | Cách làm |
|---|---|
| Claude | Tải zip từ Releases rồi vào Customize > Skills > + > Upload a skill (bật chạy mã) |
| ChatGPT | Skills > Create > Upload from your computer (gói Business, Enterprise, Edu và tương tự) |
| Grok | Skills > nhập tệp zip |
| Muse | Gửi liên kết kho mã và yêu cầu cài skill. Muốn giữ thành ứng dụng, hãy thêm: và tạo một không gian từ `assets/oracle-app.html`. Đã thử trên Muse ngày 16/12/2026 (chưa kiểm tra tải ảnh). |
| Claude Code, Codex, Cursor và các công cụ khác | `npx skills add ketherchau/liuyao-oracle` |

Menu của ứng dụng có thể thay đổi. Các bước cho Claude theo tài liệu của Anthropic; chúng tôi chưa tự thử các ứng dụng khác.

Sau đó nói: **“Chơi gieo quẻ 六爻”**

## Cách hoạt động

1. Bạn nghĩ về câu hỏi của mình.
2. Ba đồng xu được gieo sáu lần, dựng quẻ từ hào dưới lên.
3. Hào động tạo ra quẻ biến, và quy tắc của Chu Hy chọn lời cần đọc.
4. Trợ lý giải thích theo câu hỏi của bạn.

## Ngôn ngữ

Skill yêu cầu trợ lý trả lời bằng ngôn ngữ của bạn, giữ nguyên văn chữ Hán kèm bản dịch. Nút trong ứng dụng có mười ngôn ngữ; phần giải nghĩa sẵn có là tiếng Trung phồn thể trừ khi trợ lý cung cấp bản dịch. Phần giải thích có sẵn trong ứng dụng là tiếng Trung phồn thể và tiếng Anh; trợ lý sẽ dịch sang ngôn ngữ khác.

## Phát triển

```bash
python3 scripts/cast.py --test
python3 scripts/test_app.py   # needs Node.js
```

## Quyền riêng tư và giới hạn

Script và ứng dụng không dùng mạng. Nhà cung cấp trợ lý vẫn thấy cuộc trò chuyện như thường lệ. Chỉ khi bạn mở luận giải đầy đủ, sáu chữ số của quẻ mới được gửi tới oracle-prediction.vercel.app. Trang đó hiển thị lời giải và ghi lại lượt truy cập kèm mã quẻ.

**Để suy ngẫm và giải trí, không phải tư vấn y tế, pháp lý hay tài chính.**

## Giấy phép

[MIT-0](../LICENSE)
