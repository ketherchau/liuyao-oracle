"""Maintainers only: write README.md and docs/README.<lang>.md from one template. Run: python3 scripts/readme.py"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
KEYS = ("name tagline sub intro ways way best start app_way app_best chat_way chat_best card_way card_best "
        "code_way code_best watch watch_note ask ask_say ask_get q1 a1 q2 a2 q3 a3 q4 a4 install how upload "
        "plans import_zip send_link copy_dir verified say how_title s1 s2 s3 s4 lang_title lang_body "
        "dev privacy_title privacy limits license").split()

# One list per language, in KEYS order.
L = {}
L["en"] = ["English", "The 六爻 oracle game for your AI agent.", "Ask a question. Toss three coins. Read the hexagram together.",
"六爻 Oracle is an agent skill: install it once, then say you want a reading. Your agent runs the game in an app window, a card or plain chat, in your language. All 64 卦辭, 384 爻辭 and 用九/用六 are included. No account, server or API key.",
"Four ways to play", "Way", "Best for", "What you get",
"App or space", "Agents with artifacts, canvas or built-in apps", "Chat cards", "Any chat", "Image or page", "Agents that run code and share files", "Terminal", "Coding agents and scripts",
"Watch it", "Click the clip for the video.",
"What you can ask", "You say", "You get",
"Play the 六爻 oracle", "A guided game from question to reading", "Should I take the new job?", "A cast and the lines that apply to it",
"Here are my coin tosses: 7 8 9 7 8 6", "A reading of your own tosses", "Show it as an image", "A hexagram card to save or share",
"Install", "How", "Download the zip from Releases, then Customize > Skills > + > Upload a skill (code execution on)",
"Skills > Create > Upload from your computer (Business, Enterprise, Edu and similar plans)", "Skills > import the zip",
"Send it the repository link and say: install this skill", "Claude Code, Codex, Cursor and others",
"App menus change. The Claude steps follow Anthropic's documentation; we have not yet tested the other apps ourselves.", "Then say",
"How it works", "You hold a question in mind.", "Three coins are tossed six times, building the hexagram from the bottom line up.",
"Moving lines turn it into a second hexagram, and 朱熹's rule picks which texts to read.", "Your agent explains them for your question.",
"Languages", "The skill tells your agent to answer in your language, keeping 卦辭 and 爻辭 in the original Chinese with a translation.",
"Development", "Privacy and limits",
"The script makes no network requests. Your agent's provider sees your chat as usual.",
"For reflection and entertainment, not medical, legal or financial advice.", "License"]

L["zh-TW"] = ["繁體中文", "給你的 AI 助理的易經占卜遊戲。", "問一件事，擲三枚銅錢，一起解卦。",
"六爻 Oracle 是一個 agent skill：安裝一次，之後只要說想占一卦。助理會依你的語言，用應用視窗、卡片或純文字帶你玩。收錄 64 卦卦辭、384 爻辭與用九、用六。不需帳號、伺服器或 API 金鑰。",
"四種玩法", "玩法", "適合", "開始方式",
"應用或空間", "支援 artifact、canvas 或內建應用的助理", "聊天卡片", "任何聊天介面", "圖片或網頁", "能執行程式並分享檔案的助理", "終端機", "寫程式的助理與腳本",
"示範", "點擊動畫可看影片。",
"可以問什麼", "你說", "你得到",
"玩六爻占卜", "從提問到解卦的引導遊戲", "我該接受新工作嗎？", "起卦與應讀的爻辭",
"這是我擲的結果：7 8 9 7 8 6", "依你自己擲出的卦解讀", "做成圖片給我", "可儲存、分享的卦象卡",
"安裝", "步驟", "從 Releases 下載 zip，Customize > Skills > + > Upload a skill（需開啟程式執行）",
"Skills > Create > Upload from your computer（Business、Enterprise、Edu 等方案）", "Skills > 匯入 zip",
"把儲存庫連結傳給它，請它安裝這個 skill", "Claude Code、Codex、Cursor 等",
"各應用的選單可能變動。Claude 的步驟依 Anthropic 官方文件；其他應用我們尚未親自測試。", "然後說",
"運作方式", "默念你的問題。", "三枚銅錢擲六次，由初爻向上成卦。", "動爻生出之卦，依朱熹的方法決定讀哪些卦爻辭。", "助理就你的問題加以解說。",
"語言", "skill 要求助理用你的語言回答，卦辭與爻辭保留中文原文。",
"開發", "隱私與限制",
"腳本不會連網。助理的服務商照常看得到對話內容。",
"僅供反思與娛樂，並非醫療、法律或財務意見。", "授權"]

L["zh-CN"] = ["简体中文", "给你的 AI 助理的易经占卜游戏。", "问一件事，掷三枚铜钱，一起解卦。",
"六爻 Oracle 是一个 agent skill：安装一次，之后只要说想占一卦。助理会用你的语言，以应用窗口、卡片或纯文字带你玩。收录 64 卦卦辞、384 爻辞与用九、用六。无需账号、服务器或 API 密钥。",
"四种玩法", "玩法", "适合", "开始方式",
"应用或空间", "支持 artifact、canvas 或内置应用的助理", "聊天卡片", "任何聊天界面", "图片或网页", "能运行代码并分享文件的助理", "终端", "编程助理与脚本",
"演示", "点击动画可看视频。",
"可以问什么", "你说", "你得到",
"玩六爻占卜", "从提问到解卦的引导游戏", "我该接受新工作吗？", "起卦与应读的爻辞",
"这是我掷的结果：7 8 9 7 8 6", "按你自己掷出的卦解读", "做成图片给我", "可保存、分享的卦象卡",
"安装", "步骤", "从 Releases 下载 zip，Customize > Skills > + > Upload a skill（需开启代码执行）",
"Skills > Create > Upload from your computer（Business、Enterprise、Edu 等套餐）", "Skills > 导入 zip",
"把仓库链接发给它，请它安装这个 skill", "Claude Code、Codex、Cursor 等",
"各应用的菜单可能变化。Claude 的步骤依据 Anthropic 官方文档；其他应用我们尚未亲自测试。", "然后说",
"工作原理", "默念你的问题。", "三枚铜钱掷六次，从初爻向上成卦。", "动爻生出之卦，按朱熹的方法决定读哪些卦爻辞。", "助理针对你的问题加以解说。",
"语言", "skill 要求助理用你的语言回答，卦辞与爻辞保留中文原文。",
"开发", "隐私与限制",
"脚本不会联网。助理的服务商照常能看到对话内容。",
"仅供反思与娱乐，并非医疗、法律或财务意见。", "许可证"]

L["ja"] = ["日本語", "AI エージェントで遊ぶ易占いゲーム。", "問いを立て、硬貨を三枚投げ、卦を一緒に読みます。",
"六爻 Oracle はエージェントスキルです。一度入れれば、占いたいと言うだけ。エージェントがあなたの言語で、アプリ画面・カード・チャットのいずれかで進行します。64卦の卦辞、384の爻辞、用九・用六を収録。アカウントもサーバーも API キーも不要です。",
"四つの遊び方", "方法", "向いている環境", "使うもの",
"アプリ／スペース", "artifact・canvas・内蔵アプリがあるエージェント", "チャットカード", "あらゆるチャット", "画像・ページ", "コードを実行してファイルを共有できるエージェント", "ターミナル", "コーディングエージェントとスクリプト",
"デモ", "画像をクリックすると動画が見られます。",
"聞けること", "あなた", "返ってくるもの",
"六爻占いで遊びたい", "問いから解釈まで案内するゲーム", "新しい仕事を受けるべき？", "卦と、読むべき辞",
"投げた結果は 7 8 9 7 8 6 です", "自分の投げた結果の解釈", "画像にして", "保存・共有できる卦のカード",
"インストール", "手順", "Releases から zip を入手し、Customize > Skills > + > Upload a skill（コード実行を有効に）",
"Skills > Create > Upload from your computer（Business、Enterprise、Edu などのプラン）", "Skills > zip を取り込む",
"リポジトリの URL を送り、このスキルを入れてと頼む", "Claude Code、Codex、Cursor など",
"各アプリのメニューは変わることがあります。Claude の手順は Anthropic の公式文書に基づきます。他のアプリは未検証です。", "そして話しかけます",
"仕組み", "問いを心に念じます。", "三枚の硬貨を六回投げ、下の爻から卦を組み立てます。", "変爻があれば之卦ができ、朱熹の方法で読む辞を決めます。", "エージェントがあなたの問いに沿って説明します。",
"言語", "スキルはエージェントにあなたの言語で答えるよう指示し、卦辞と爻辞は漢文の原文と訳で示します。",
"開発", "プライバシーと注意",
"スクリプトは通信しません。会話はいつも通りエージェントの提供元に見えます。",
"内省と娯楽のためのもので、医療・法律・金融の助言ではありません。", "ライセンス"]

L["ko"] = ["한국어", "AI 에이전트와 함께하는 주역 점 게임.", "질문하고, 동전 세 개를 던지고, 괘를 함께 읽습니다.",
"六爻 Oracle은 에이전트 스킬입니다. 한 번 설치하면 점을 보고 싶다고 말하기만 하면 됩니다. 에이전트가 당신의 언어로 앱 창, 카드, 채팅 중 하나로 진행합니다. 64괘의 괘사, 384개 효사, 用九·用六을 담았습니다. 계정, 서버, API 키가 필요 없습니다.",
"네 가지 방법", "방법", "적합한 환경", "사용하는 것",
"앱 또는 공간", "artifact, canvas, 내장 앱이 있는 에이전트", "채팅 카드", "모든 채팅", "이미지 또는 페이지", "코드를 실행하고 파일을 공유하는 에이전트", "터미널", "코딩 에이전트와 스크립트",
"미리 보기", "움직이는 그림을 누르면 영상이 열립니다.",
"물어볼 수 있는 것", "이렇게 말하면", "이렇게 답합니다",
"육효 점 게임 하자", "질문부터 풀이까지 안내하는 게임", "새 직장을 받아들여야 할까?", "괘와 읽어야 할 효사",
"내가 던진 결과는 7 8 9 7 8 6", "직접 던진 결과의 풀이", "이미지로 보여 줘", "저장하고 공유할 수 있는 괘 카드",
"설치", "방법", "Releases에서 zip을 받고 Customize > Skills > + > Upload a skill (코드 실행 켜기)",
"Skills > Create > Upload from your computer (Business, Enterprise, Edu 등 요금제)", "Skills > zip 가져오기",
"저장소 링크를 보내고 이 스킬을 설치해 달라고 하기", "Claude Code, Codex, Cursor 등",
"앱 메뉴는 바뀔 수 있습니다. Claude 절차는 Anthropic 문서를 따랐고, 다른 앱은 아직 직접 시험하지 않았습니다.", "그런 다음 말하세요",
"작동 방식", "마음속에 질문을 떠올립니다.", "동전 세 개를 여섯 번 던져 아래 효부터 괘를 만듭니다.", "동효가 있으면 지괘가 생기고, 주희의 방법으로 읽을 글을 정합니다.", "에이전트가 당신의 질문에 맞춰 설명합니다.",
"언어", "스킬은 에이전트가 당신의 언어로 답하게 하며, 괘사와 효사는 한문 원문과 번역을 함께 보여 줍니다.",
"개발", "개인정보와 한계",
"스크립트는 네트워크를 사용하지 않습니다. 대화는 평소처럼 에이전트 제공사에게 보입니다.",
"성찰과 재미를 위한 것이며 의료, 법률, 금융 조언이 아닙니다.", "라이선스"]

L["es"] = ["Español", "El juego del oráculo del I Ching para tu agente de IA.", "Haz una pregunta, lanza tres monedas y lean juntos el hexagrama.",
"六爻 Oracle es una skill para agentes: la instalas una vez y luego pides una lectura. Tu agente dirige el juego en una ventana de app, en tarjetas o en texto, en tu idioma. Incluye los 64 dictámenes, los 384 textos de las líneas y 用九/用六. Sin cuenta, servidor ni clave de API.",
"Cuatro formas de jugar", "Forma", "Ideal para", "Qué se usa",
"App o espacio", "Agentes con artifacts, canvas o apps integradas", "Tarjetas en el chat", "Cualquier chat", "Imagen o página", "Agentes que ejecutan código y comparten archivos", "Terminal", "Agentes de programación y scripts",
"Míralo", "Haz clic en la animación para ver el vídeo.",
"Qué puedes pedir", "Dices", "Recibes",
"Juguemos al oráculo 六爻", "Un juego guiado de la pregunta a la lectura", "¿Acepto el nuevo trabajo?", "Una tirada y las líneas que le corresponden",
"Mis tiradas son: 7 8 9 7 8 6", "La lectura de tus propias tiradas", "Muéstralo como imagen", "Una tarjeta del hexagrama para guardar o compartir",
"Instalación", "Cómo", "Descarga el zip de Releases y ve a Customize > Skills > + > Upload a skill (con ejecución de código)",
"Skills > Create > Upload from your computer (planes Business, Enterprise, Edu y similares)", "Skills > importar el zip",
"Envíale el enlace del repositorio y pídele que instale la skill", "Claude Code, Codex, Cursor y otros",
"Los menús cambian. Los pasos de Claude siguen la documentación de Anthropic; las otras apps aún no las hemos probado.", "Luego di",
"Cómo funciona", "Ten tu pregunta presente.", "Se lanzan tres monedas seis veces y el hexagrama se forma de abajo arriba.",
"Las líneas móviles dan un segundo hexagrama y la regla de Zhu Xi decide qué textos leer.", "Tu agente los explica según tu pregunta.",
"Idiomas", "La skill pide al agente responder en tu idioma, con los textos originales en chino y su traducción.",
"Desarrollo", "Privacidad y límites",
"El script no usa la red. El proveedor de tu agente ve el chat como siempre.",
"Para reflexionar y entretenerse; no es consejo médico, legal ni financiero.", "Licencia"]

L["fr"] = ["Français", "Le jeu-oracle du Yi Jing pour votre agent IA.", "Posez une question, lancez trois pièces et lisez ensemble l’hexagramme.",
"六爻 Oracle est une skill pour agents : installez-la une fois, puis demandez un tirage. Votre agent mène le jeu dans une fenêtre d’application, en cartes ou en texte, dans votre langue. Les 64 jugements, les 384 textes des traits et 用九/用六 sont inclus. Ni compte, ni serveur, ni clé d’API.",
"Quatre façons de jouer", "Mode", "Idéal pour", "Ce qui est utilisé",
"Application ou espace", "Agents avec artifacts, canvas ou applications intégrées", "Cartes dans le chat", "Tout chat", "Image ou page", "Agents qui exécutent du code et partagent des fichiers", "Terminal", "Agents de code et scripts",
"Aperçu", "Cliquez sur l’animation pour voir la vidéo.",
"Ce que vous pouvez demander", "Vous dites", "Vous obtenez",
"Jouons à l’oracle 六爻", "Un jeu guidé de la question à la lecture", "Dois-je accepter ce poste ?", "Un tirage et les traits à lire",
"Voici mes lancers : 7 8 9 7 8 6", "La lecture de vos propres lancers", "Montre-le en image", "Une carte de l’hexagramme à garder ou partager",
"Installation", "Comment", "Téléchargez le zip dans Releases puis Customize > Skills > + > Upload a skill (exécution de code activée)",
"Skills > Create > Upload from your computer (offres Business, Enterprise, Edu et similaires)", "Skills > importer le zip",
"Envoyez-lui le lien du dépôt et demandez d’installer la skill", "Claude Code, Codex, Cursor et autres",
"Les menus évoluent. Les étapes Claude suivent la documentation d’Anthropic ; nous n’avons pas encore testé les autres applications.", "Puis dites",
"Fonctionnement", "Gardez votre question à l’esprit.", "Trois pièces sont lancées six fois ; l’hexagramme se construit de bas en haut.",
"Les traits mutants donnent un second hexagramme, et la règle de Zhu Xi désigne les textes à lire.", "Votre agent les explique au regard de votre question.",
"Langues", "La skill demande à l’agent de répondre dans votre langue, avec les textes chinois d’origine et leur traduction.",
"Développement", "Confidentialité et limites",
"Le script n’utilise pas le réseau. Le fournisseur de votre agent voit la conversation comme d’habitude.",
"Pour la réflexion et le divertissement ; pas un avis médical, juridique ou financier.", "Licence"]

L["de"] = ["Deutsch", "Das I-Ging-Orakelspiel für deinen KI-Agenten.", "Stell eine Frage, wirf drei Münzen und lest das Hexagramm gemeinsam.",
"六爻 Oracle ist ein Agent Skill: einmal installieren, dann um eine Deutung bitten. Dein Agent führt das Spiel in einem App-Fenster, in Karten oder als Text, in deiner Sprache. Alle 64 Urteile, 384 Linientexte und 用九/用六 sind enthalten. Ohne Konto, Server oder API-Schlüssel.",
"Vier Spielweisen", "Weg", "Geeignet für", "Was genutzt wird",
"App oder Space", "Agenten mit Artifacts, Canvas oder eingebauten Apps", "Karten im Chat", "Jeden Chat", "Bild oder Seite", "Agenten, die Code ausführen und Dateien teilen", "Terminal", "Coding-Agenten und Skripte",
"Ansehen", "Ein Klick auf die Animation öffnet das Video.",
"Was du fragen kannst", "Du sagst", "Du bekommst",
"Spielen wir das 六爻-Orakel", "Ein geführtes Spiel von der Frage zur Deutung", "Soll ich die neue Stelle annehmen?", "Einen Wurf und die dazu gehörenden Linien",
"Meine Würfe: 7 8 9 7 8 6", "Eine Deutung deiner eigenen Würfe", "Zeig es als Bild", "Eine Hexagramm-Karte zum Speichern oder Teilen",
"Installation", "So geht’s", "Zip aus den Releases laden, dann Customize > Skills > + > Upload a skill (Codeausführung an)",
"Skills > Create > Upload from your computer (Business, Enterprise, Edu und ähnliche Tarife)", "Skills > Zip importieren",
"Den Repository-Link senden und um Installation des Skills bitten", "Claude Code, Codex, Cursor und andere",
"Menüs ändern sich. Die Claude-Schritte folgen der Anthropic-Dokumentation; die anderen Apps haben wir noch nicht selbst getestet.", "Dann sag",
"So funktioniert es", "Du hältst eine Frage im Sinn.", "Drei Münzen werden sechsmal geworfen; das Hexagramm wächst von unten nach oben.",
"Wandelnde Linien ergeben ein zweites Hexagramm, und Zhu Xis Regel bestimmt, welche Texte zu lesen sind.", "Dein Agent erklärt sie mit Blick auf deine Frage.",
"Sprachen", "Der Skill weist den Agenten an, in deiner Sprache zu antworten, mit chinesischem Originaltext und Übersetzung.",
"Entwicklung", "Datenschutz und Grenzen",
"Das Skript nutzt kein Netzwerk. Der Anbieter deines Agenten sieht den Chat wie gewohnt.",
"Zum Nachdenken und zur Unterhaltung, keine medizinische, rechtliche oder finanzielle Beratung.", "Lizenz"]

L["pt-BR"] = ["Português (Brasil)", "O jogo do oráculo I Ching para o seu agente de IA.", "Faça uma pergunta, jogue três moedas e leiam juntos o hexagrama.",
"六爻 Oracle é uma skill para agentes: instale uma vez e depois peça uma leitura. O agente conduz o jogo em uma janela de app, em cartões ou em texto, no seu idioma. Inclui os 64 julgamentos, os 384 textos das linhas e 用九/用六. Sem conta, servidor ou chave de API.",
"Quatro formas de jogar", "Forma", "Ideal para", "O que é usado",
"App ou espaço", "Agentes com artifacts, canvas ou apps integrados", "Cartões no chat", "Qualquer chat", "Imagem ou página", "Agentes que executam código e compartilham arquivos", "Terminal", "Agentes de programação e scripts",
"Veja", "Clique na animação para ver o vídeo.",
"O que você pode pedir", "Você diz", "Você recebe",
"Vamos jogar o oráculo 六爻", "Um jogo guiado da pergunta à leitura", "Devo aceitar o novo emprego?", "Um lance e as linhas que se aplicam",
"Meus lances: 7 8 9 7 8 6", "A leitura dos seus próprios lances", "Mostre como imagem", "Um cartão do hexagrama para salvar ou compartilhar",
"Instalação", "Como", "Baixe o zip em Releases e vá em Customize > Skills > + > Upload a skill (execução de código ativada)",
"Skills > Create > Upload from your computer (planos Business, Enterprise, Edu e similares)", "Skills > importar o zip",
"Envie o link do repositório e peça para instalar a skill", "Claude Code, Codex, Cursor e outros",
"Os menus mudam. Os passos do Claude seguem a documentação da Anthropic; os outros apps ainda não testamos.", "Depois diga",
"Como funciona", "Mantenha sua pergunta em mente.", "Três moedas são jogadas seis vezes, formando o hexagrama de baixo para cima.",
"Linhas mutantes geram um segundo hexagrama, e a regra de Zhu Xi define quais textos ler.", "O agente os explica de acordo com a sua pergunta.",
"Idiomas", "A skill pede que o agente responda no seu idioma, mantendo o chinês original com tradução.",
"Desenvolvimento", "Privacidade e limites",
"O script não usa a rede. O provedor do seu agente vê o chat como de costume.",
"Para reflexão e diversão; não é orientação médica, jurídica ou financeira.", "Licença"]

L["vi"] = ["Tiếng Việt", "Trò chơi gieo quẻ Kinh Dịch cho trợ lý AI của bạn.", "Đặt câu hỏi, gieo ba đồng xu và cùng đọc quẻ.",
"六爻 Oracle là một agent skill: cài một lần rồi chỉ cần nói bạn muốn gieo quẻ. Trợ lý dẫn trò chơi bằng cửa sổ ứng dụng, thẻ hoặc văn bản, bằng ngôn ngữ của bạn. Có đủ 64 quái từ, 384 hào từ và 用九/用六. Không cần tài khoản, máy chủ hay khóa API.",
"Bốn cách chơi", "Cách", "Phù hợp với", "Dùng gì",
"Ứng dụng hoặc không gian", "Trợ lý có artifact, canvas hoặc ứng dụng tích hợp", "Thẻ trong khung chat", "Mọi khung chat", "Ảnh hoặc trang", "Trợ lý chạy được mã và chia sẻ tệp", "Terminal", "Trợ lý lập trình và script",
"Xem thử", "Bấm vào ảnh động để xem video.",
"Bạn có thể hỏi gì", "Bạn nói", "Bạn nhận được",
"Chơi gieo quẻ 六爻", "Trò chơi dẫn từ câu hỏi đến lời giải", "Tôi có nên nhận việc mới?", "Một quẻ và các hào cần đọc",
"Kết quả tôi gieo: 7 8 9 7 8 6", "Luận giải từ chính lần gieo của bạn", "Hiển thị bằng ảnh", "Thẻ quẻ để lưu hoặc chia sẻ",
"Cài đặt", "Cách làm", "Tải zip từ Releases rồi vào Customize > Skills > + > Upload a skill (bật chạy mã)",
"Skills > Create > Upload from your computer (gói Business, Enterprise, Edu và tương tự)", "Skills > nhập tệp zip",
"Gửi liên kết kho mã và yêu cầu cài skill", "Claude Code, Codex, Cursor và các công cụ khác",
"Menu của ứng dụng có thể thay đổi. Các bước cho Claude theo tài liệu của Anthropic; chúng tôi chưa tự thử các ứng dụng khác.", "Sau đó nói",
"Cách hoạt động", "Bạn nghĩ về câu hỏi của mình.", "Ba đồng xu được gieo sáu lần, dựng quẻ từ hào dưới lên.",
"Hào động tạo ra quẻ biến, và quy tắc của Chu Hy chọn lời cần đọc.", "Trợ lý giải thích theo câu hỏi của bạn.",
"Ngôn ngữ", "Skill yêu cầu trợ lý trả lời bằng ngôn ngữ của bạn, giữ nguyên văn chữ Hán kèm bản dịch.",
"Phát triển", "Quyền riêng tư và giới hạn",
"Script không dùng mạng. Nhà cung cấp trợ lý vẫn thấy cuộc trò chuyện như thường lệ.",
"Để suy ngẫm và giải trí, không phải tư vấn y tế, pháp lý hay tài chính.", "Giấy phép"]

NOTE = {
    "en": "An example interface. Your agent designs its own from SKILL.md.",
    "zh-TW": "示範介面。你的助理會依 SKILL.md 自行設計。",
    "zh-CN": "示例界面。你的助手会按 SKILL.md 自行设计。",
    "ja": "画面は一例です。エージェントが SKILL.md に沿って独自に作ります。",
    "ko": "예시 화면입니다. 에이전트가 SKILL.md에 따라 직접 디자인합니다.",
    "es": "Una interfaz de ejemplo. Tu agente diseña la suya a partir de SKILL.md.",
    "fr": "Une interface d’exemple. Votre agent conçoit la sienne à partir de SKILL.md.",
    "de": "Eine Beispieloberfläche. Dein Agent gestaltet seine eigene nach SKILL.md.",
    "pt-BR": "Uma interface de exemplo. Seu agente cria a própria a partir do SKILL.md.",
    "vi": "Giao diện minh họa. Trợ lý sẽ tự thiết kế dựa trên SKILL.md.",
}
for code, strings in L.items():
    strings[KEYS.index("watch_note")] = NOTE[code]

EXTRA_KEYS = ["nav_quick", "nav_skill", "nav_privacy", "why_title", "why1", "why2", "why3", "prompt_intro", "prompt", "credit"]
EXTRA = {
    "en": ["Quick start", "The skill", "Privacy", "Why 六爻 Oracle?", "**No app to install.** It runs in any agent chat that can load a skill: Claude, ChatGPT, Grok, Muse, Claude Code, Codex, Cursor and more.", "**No server, account or AI on our side.** A small standard-library script casts the coins; your agent does the talking, the interface and the translating.", "**Faithful to the classic.** All 64 卦辭, 384 爻辭 and 用九/用六, 朱熹's rule for moving lines, and one cast per question (一事不二占).", "Or paste this once:", "Install the 六爻 oracle skill from https://github.com/ketherchau/liuyao-oracle, create a space for it if you can, then start a game.", "Banner made with <a href=\"https://gemini.google.com/\">Gemini</a>, film made with <a href=\"https://github.com/heygen-com/hyperframes\">HyperFrames</a>."],
    "zh-TW": ["快速開始", "Skill 本體", "隱私", "為什麼選六爻 Oracle？", "**不必安裝應用。** 任何能載入 skill 的助理聊天都能玩：Claude、ChatGPT、Grok、Muse、Claude Code、Codex、Cursor 等。", "**我們這邊沒有伺服器、帳號或 AI。** 一支只用標準函式庫的小腳本負責擲幣；對話、介面與翻譯都由你的助理完成。", "**忠於經典。** 64 卦卦辭、384 爻辭與用九、用六齊全，動爻依朱熹之法，一事一占（一事不二占）。", "或者貼上這一段：", "Install the 六爻 oracle skill from https://github.com/ketherchau/liuyao-oracle, create a space for it if you can, then start a game.", "橫幅圖由 <a href=\"https://gemini.google.com/\">Gemini</a> 製作，影片由 <a href=\"https://github.com/heygen-com/hyperframes\">HyperFrames</a> 製作。"],
    "zh-CN": ["快速开始", "Skill 本体", "隐私", "为什么选六爻 Oracle？", "**无需安装应用。** 任何能加载 skill 的助手聊天都能玩：Claude、ChatGPT、Grok、Muse、Claude Code、Codex、Cursor 等。", "**我们这边没有服务器、账号或 AI。** 一个只用标准库的小脚本负责掷币；对话、界面与翻译都由你的助手完成。", "**忠于经典。** 64 卦卦辞、384 爻辞与用九、用六齐全，动爻依朱熹之法，一事一占（一事不二占）。", "或者粘贴这一段：", "Install the 六爻 oracle skill from https://github.com/ketherchau/liuyao-oracle, create a space for it if you can, then start a game.", "横幅图由 <a href=\"https://gemini.google.com/\">Gemini</a> 制作，视频由 <a href=\"https://github.com/heygen-com/hyperframes\">HyperFrames</a> 制作。"],
    "ja": ["クイックスタート", "スキル本体", "プライバシー", "なぜ六爻 Oracle？", "**アプリのインストール不要。** スキルを読み込めるエージェントのチャットなら動きます。Claude、ChatGPT、Grok、Muse、Claude Code、Codex、Cursor など。", "**こちら側にサーバーもアカウントも AI もありません。** 標準ライブラリだけの小さなスクリプトが硬貨を投げ、会話・画面・翻訳はあなたのエージェントが担当します。", "**古典に忠実。** 64卦の卦辞、384の爻辞、用九・用六をすべて収録。変爻は朱熹の方法で、一事につき一占（一事不二占）。", "または、これを一度貼り付けます：", "Install the 六爻 oracle skill from https://github.com/ketherchau/liuyao-oracle, create a space for it if you can, then start a game.", "バナーは <a href=\"https://gemini.google.com/\">Gemini</a>、動画は <a href=\"https://github.com/heygen-com/hyperframes\">HyperFrames</a> で作成しました。"],
    "ko": ["빠른 시작", "스킬 본문", "개인정보", "왜 六爻 Oracle인가요?", "**앱 설치가 필요 없습니다.** 스킬을 불러올 수 있는 에이전트 채팅이면 어디서나 동작합니다. Claude, ChatGPT, Grok, Muse, Claude Code, Codex, Cursor 등.", "**우리 쪽에는 서버도 계정도 AI도 없습니다.** 표준 라이브러리만 쓰는 작은 스크립트가 동전을 던지고, 대화·화면·번역은 에이전트가 맡습니다.", "**고전에 충실합니다.** 64괘의 괘사, 384개 효사, 用九·用六을 모두 담았고, 동효는 주희의 방법을 따르며, 한 가지 일에 한 번만 점칩니다(一事不二占).", "또는 이것을 한 번 붙여 넣으세요:", "Install the 六爻 oracle skill from https://github.com/ketherchau/liuyao-oracle, create a space for it if you can, then start a game.", "배너는 <a href=\"https://gemini.google.com/\">Gemini</a>, 영상은 <a href=\"https://github.com/heygen-com/hyperframes\">HyperFrames</a>로 만들었습니다."],
    "es": ["Inicio rápido", "La skill", "Privacidad", "¿Por qué 六爻 Oracle?", "**Sin app que instalar.** Funciona en cualquier chat de agente que cargue skills: Claude, ChatGPT, Grok, Muse, Claude Code, Codex, Cursor y más.", "**Sin servidor, cuenta ni IA de nuestra parte.** Un pequeño script con la biblioteca estándar lanza las monedas; tu agente pone la conversación, la interfaz y la traducción.", "**Fiel al clásico.** Los 64 dictámenes, los 384 textos de las líneas y 用九/用六, la regla de 朱熹 para las líneas móviles y una sola tirada por pregunta (一事不二占).", "O pega esto una vez:", "Install the 六爻 oracle skill from https://github.com/ketherchau/liuyao-oracle, create a space for it if you can, then start a game.", "Banner hecho con <a href=\"https://gemini.google.com/\">Gemini</a>, vídeo hecho con <a href=\"https://github.com/heygen-com/hyperframes\">HyperFrames</a>."],
    "fr": ["Démarrage rapide", "La skill", "Confidentialité", "Pourquoi 六爻 Oracle ?", "**Aucune appli à installer.** Il fonctionne dans tout chat d’agent qui charge des skills : Claude, ChatGPT, Grok, Muse, Claude Code, Codex, Cursor et d’autres.", "**Ni serveur, ni compte, ni IA de notre côté.** Un petit script en bibliothèque standard lance les pièces ; votre agent assure la conversation, l’interface et la traduction.", "**Fidèle au classique.** Les 64 jugements, les 384 textes des traits et 用九/用六, la règle de 朱熹 pour les traits mutants, et un seul tirage par question (一事不二占).", "Ou collez ceci une fois :", "Install the 六爻 oracle skill from https://github.com/ketherchau/liuyao-oracle, create a space for it if you can, then start a game.", "Bannière créée avec <a href=\"https://gemini.google.com/\">Gemini</a>, film créé avec <a href=\"https://github.com/heygen-com/hyperframes\">HyperFrames</a>."],
    "de": ["Schnellstart", "Der Skill", "Datenschutz", "Warum 六爻 Oracle?", "**Keine App zu installieren.** Läuft in jedem Agenten-Chat, der Skills laden kann: Claude, ChatGPT, Grok, Muse, Claude Code, Codex, Cursor und mehr.", "**Auf unserer Seite kein Server, kein Konto, keine KI.** Ein kleines Skript mit der Standardbibliothek wirft die Münzen; Gespräch, Oberfläche und Übersetzung übernimmt dein Agent.", "**Treu zum Klassiker.** Alle 64 Urteile, 384 Linientexte und 用九/用六, 朱熹s Regel für wandelnde Linien und ein Wurf pro Frage (一事不二占).", "Oder füge einmalig dies ein:", "Install the 六爻 oracle skill from https://github.com/ketherchau/liuyao-oracle, create a space for it if you can, then start a game.", "Banner mit <a href=\"https://gemini.google.com/\">Gemini</a> erstellt, Film mit <a href=\"https://github.com/heygen-com/hyperframes\">HyperFrames</a>."],
    "pt-BR": ["Início rápido", "A skill", "Privacidade", "Por que 六爻 Oracle?", "**Sem app para instalar.** Funciona em qualquer chat de agente que carregue skills: Claude, ChatGPT, Grok, Muse, Claude Code, Codex, Cursor e outros.", "**Sem servidor, conta ou IA do nosso lado.** Um pequeno script com a biblioteca padrão joga as moedas; seu agente cuida da conversa, da interface e da tradução.", "**Fiel ao clássico.** Os 64 julgamentos, os 384 textos das linhas e 用九/用六, a regra de 朱熹 para linhas mutantes e um único lance por pergunta (一事不二占).", "Ou cole isto uma vez:", "Install the 六爻 oracle skill from https://github.com/ketherchau/liuyao-oracle, create a space for it if you can, then start a game.", "Banner feito com <a href=\"https://gemini.google.com/\">Gemini</a>, vídeo feito com <a href=\"https://github.com/heygen-com/hyperframes\">HyperFrames</a>."],
    "vi": ["Bắt đầu nhanh", "Skill", "Quyền riêng tư", "Vì sao chọn 六爻 Oracle?", "**Không cần cài ứng dụng.** Chạy trong mọi cuộc trò chuyện với trợ lý có thể nạp skill: Claude, ChatGPT, Grok, Muse, Claude Code, Codex, Cursor và hơn nữa.", "**Phía chúng tôi không có máy chủ, tài khoản hay AI.** Một script nhỏ chỉ dùng thư viện chuẩn gieo đồng xu; trợ lý của bạn lo trò chuyện, giao diện và dịch thuật.", "**Trung thành với kinh điển.** Đủ 64 quẻ từ, 384 hào từ và 用九/用六, quy tắc Chu Hy cho hào động, và mỗi câu hỏi chỉ gieo một lần (一事不二占).", "Hoặc dán đoạn này một lần:", "Install the 六爻 oracle skill from https://github.com/ketherchau/liuyao-oracle, create a space for it if you can, then start a game.", "Banner làm bằng <a href=\"https://gemini.google.com/\">Gemini</a>, video làm bằng <a href=\"https://github.com/heygen-com/hyperframes\">HyperFrames</a>."],
}

MUSE_KEYS = ["nav_muse", "muse_row", "muse_title", "muse_intro", "muse_h1", "muse_one", "md1", "md2", "md3", "muse_split", "muse_h2", "muse_h3", "sp1", "sp2", "sp3", "muse_h4", "t1", "t2"]
MUSE = {
    "en": ["In Muse", "Paste one message: [steps below](#muse)", "Using it in Muse", "[Muse](https://muse.ai) is Meta's personal AI agent. It can install a skill from a GitHub link and build a **space**, a small app inside Muse. You paste one message; there is nothing to install by hand.", "1. Install the skill", "Open Muse and send:", "**Review first:** the message asks Muse to tell you what the skill does and what it runs before installing.", "**Install and test:** the script uses only Python's standard library. You can ask Muse to run `python3 scripts/cast.py --test`.", "**Your yes before the space:** it is only created if you ask or agree. You can also start in chat and ask for the space later.", "Or one step at a time:", "2. Start playing", "3. The space", "Muse designs it from the spec in `SKILL.md`: your question, six coin tosses, the hexagram and the reading.", "Reinstalling or updating should reuse the space you have, not make a second one. To remove it, ask Muse to delete the space; the skill keeps working in chat.", "To check it, compare a result with `cast.py`: ask Muse to run the check cases in `SKILL.md` against the space.", "If something is off", "**Muse cannot find the skill:** paste the GitHub link again and say “install this skill”.", "**The space shows different lines or text from the script:** tell Muse to rebuild it following `SKILL.md` exactly."],
    "zh-TW": ["在 Muse 使用", "貼上一句話即可：[步驟見下](#muse)", "在 Muse 使用", "[Muse](https://muse.ai) 是 Meta 的個人 AI 助理。它能從 GitHub 連結安裝 skill，並建立**空間**（Muse 內的小應用）。你只需貼上一句話，不必手動安裝。", "1. 安裝 skill", "打開 Muse，傳送：", "**先審查：**這句話請 Muse 在安裝前先告訴你這個 skill 做什麼、會執行什麼。", "**安裝並測試：**腳本只用 Python 標準函式庫。可以請 Muse 執行 `python3 scripts/cast.py --test`。", "**建立空間前先經你同意：**只有你要求或同意時才建立。也可以先在聊天中玩，之後再要空間。", "或分步傳送：", "2. 開始玩", "3. 空間", "Muse 依 `SKILL.md` 的規格自行設計：提問、六次擲幣、卦象與解讀。", "重新安裝或更新時應沿用現有空間，不另建一個。要移除，請 Muse 刪除空間；聊天中仍可使用 skill。", "想核對的話，請 Muse 用 `SKILL.md` 的核對案例檢查空間，結果應與 `cast.py` 一致。", "遇到問題", "**Muse 找不到 skill：**再貼一次 GitHub 連結並說「安裝這個 skill」。", "**空間的爻或文字與腳本不同：**請 Muse 嚴格依照 `SKILL.md` 重建。"],
    "zh-CN": ["在 Muse 使用", "粘贴一句话即可：[步骤见下](#muse)", "在 Muse 使用", "[Muse](https://muse.ai) 是 Meta 的个人 AI 助手。它能从 GitHub 链接安装 skill，并创建**空间**（Muse 内的小应用）。你只需粘贴一句话，无需手动安装。", "1. 安装 skill", "打开 Muse，发送：", "**先审查：**这句话请 Muse 在安装前先告诉你这个 skill 做什么、会运行什么。", "**安装并测试：**脚本只用 Python 标准库。可以请 Muse 运行 `python3 scripts/cast.py --test`。", "**创建空间前先经你同意：**只有你要求或同意时才创建。也可以先在聊天中玩，之后再要空间。", "或分步发送：", "2. 开始玩", "3. 空间", "Muse 按 `SKILL.md` 的规格自行设计：提问、六次掷币、卦象与解读。", "重新安装或更新时应沿用现有空间，不另建一个。要移除，请 Muse 删除空间；聊天中仍可使用 skill。", "想核对的话，请 Muse 用 `SKILL.md` 的核对案例检查空间，结果应与 `cast.py` 一致。", "遇到问题", "**Muse 找不到 skill：**再贴一次 GitHub 链接并说“安装这个 skill”。", "**空间的爻或文字与脚本不同：**请 Muse 严格按照 `SKILL.md` 重建。"],
    "ja": ["Muse で使う", "メッセージを1つ貼るだけ：[手順は下](#muse)", "Muse で使う", "[Muse](https://muse.ai) は Meta のパーソナル AI エージェントです。GitHub のリンクからスキルを入れ、**スペース**（Muse 内の小さなアプリ）を作れます。手作業のインストールは不要です。", "1. スキルを入れる", "Muse を開いて送ります：", "**まず確認：**インストール前に、スキルの内容と実行するものを説明するよう頼んでいます。", "**インストールとテスト：**スクリプトは Python 標準ライブラリのみ。`python3 scripts/cast.py --test` の実行を頼めます。", "**スペースは同意してから：**頼むか同意した場合だけ作ります。先にチャットで遊んでもかまいません。", "一つずつ進める場合：", "2. 遊ぶ", "3. スペース", "Muse が `SKILL.md` の仕様に沿って作ります：問い、6回のコイン投げ、卦、解釈。", "再インストールや更新では既存のスペースを使い回し、二つ目は作りません。削除するには Muse に頼みます。スキルはチャットで引き続き使えます。", "確認するには、`SKILL.md` の確認ケースをスペースで試すよう頼みます。結果は `cast.py` と一致するはずです。", "うまくいかないとき", "**スキルが見つからない：**GitHub のリンクをもう一度貼り、「このスキルを入れて」と伝えます。", "**スペースの爻や文がスクリプトと違う：**`SKILL.md` どおりに作り直すよう頼みます。"],
    "ko": ["Muse에서 사용", "메시지 하나만 붙여 넣기: [아래 단계](#muse)", "Muse에서 사용하기", "[Muse](https://muse.ai)는 Meta의 개인 AI 에이전트입니다. GitHub 링크로 스킬을 설치하고 **스페이스**(Muse 안의 작은 앱)를 만들 수 있습니다. 직접 설치할 것은 없습니다.", "1. 스킬 설치", "Muse를 열고 보내세요:", "**먼저 검토:** 설치 전에 스킬이 무엇을 하고 무엇을 실행하는지 알려 달라고 요청합니다.", "**설치와 테스트:** 스크립트는 Python 표준 라이브러리만 사용합니다. `python3 scripts/cast.py --test` 실행을 요청할 수 있습니다.", "**스페이스는 동의 후:** 요청하거나 동의할 때만 만듭니다. 먼저 채팅에서 즐겨도 됩니다.", "또는 한 단계씩:", "2. 시작하기", "3. 스페이스", "Muse가 `SKILL.md`의 사양에 따라 직접 디자인합니다: 질문, 동전 여섯 번 던지기, 괘, 풀이.", "다시 설치하거나 업데이트할 때는 기존 스페이스를 재사용해야 합니다. 없애려면 Muse에게 삭제를 요청하세요. 스킬은 채팅에서 계속 작동합니다.", "확인하려면 `SKILL.md`의 점검 사례를 스페이스에 적용해 달라고 하세요. 결과는 `cast.py`와 같아야 합니다.", "문제가 있을 때", "**스킬을 찾지 못하면:** GitHub 링크를 다시 붙여 넣고 “이 스킬을 설치해 줘”라고 하세요.", "**스페이스의 효나 글이 스크립트와 다르면:** `SKILL.md`를 그대로 따라 다시 만들라고 하세요."],
    "es": ["En Muse", "Pega un solo mensaje: [pasos abajo](#muse)", "Usarlo en Muse", "[Muse](https://muse.ai) es el agente personal de IA de Meta. Puede instalar una skill desde un enlace de GitHub y crear un **espacio**, una pequeña app dentro de Muse. No hay nada que instalar a mano.", "1. Instalar la skill", "Abre Muse y envía:", "**Primero revisar:** el mensaje pide a Muse que explique qué hace la skill y qué ejecuta antes de instalarla.", "**Instalar y probar:** el script usa solo la biblioteca estándar de Python. Puedes pedir que ejecute `python3 scripts/cast.py --test`.", "**Tu sí antes del espacio:** solo se crea si lo pides o aceptas. También puedes empezar en el chat y pedirlo después.", "O paso a paso:", "2. Empezar a jugar", "3. El espacio", "Muse lo diseña según la especificación de `SKILL.md`: tu pregunta, seis lanzamientos, el hexagrama y la lectura.", "Al reinstalar o actualizar debe reutilizar tu espacio, no crear otro. Para quitarlo, pide a Muse que lo borre; la skill sigue funcionando en el chat.", "Para comprobarlo, pide a Muse que pruebe los casos de `SKILL.md` en el espacio; deben coincidir con `cast.py`.", "Si algo falla", "**Muse no encuentra la skill:** pega de nuevo el enlace de GitHub y di «instala esta skill».", "**El espacio muestra líneas o textos distintos del script:** pide que lo reconstruya siguiendo `SKILL.md` al pie de la letra."],
    "fr": ["Dans Muse", "Collez un seul message : [étapes ci-dessous](#muse)", "L’utiliser dans Muse", "[Muse](https://muse.ai) est l’agent IA personnel de Meta. Il peut installer une skill depuis un lien GitHub et créer un **espace**, une petite appli dans Muse. Rien à installer à la main.", "1. Installer la skill", "Ouvrez Muse et envoyez :", "**D’abord vérifier :** le message demande à Muse d’expliquer ce que fait la skill et ce qu’elle exécute avant de l’installer.", "**Installer et tester :** le script n’utilise que la bibliothèque standard de Python. Vous pouvez demander `python3 scripts/cast.py --test`.", "**Votre accord avant l’espace :** il n’est créé que si vous le demandez ou l’acceptez. Vous pouvez aussi commencer dans le chat.", "Ou étape par étape :", "2. Jouer", "3. L’espace", "Muse le conçoit d’après la spécification de `SKILL.md` : votre question, six lancers, l’hexagramme et la lecture.", "Une réinstallation ou mise à jour doit réutiliser votre espace, sans en créer un second. Pour le retirer, demandez à Muse de le supprimer ; la skill reste utilisable dans le chat.", "Pour vérifier, demandez à Muse de passer les cas de contrôle de `SKILL.md` sur l’espace ; ils doivent concorder avec `cast.py`.", "En cas de problème", "**Muse ne trouve pas la skill :** recollez le lien GitHub et dites « installe cette skill ».", "**L’espace affiche des traits ou des textes différents du script :** demandez de le reconstruire en suivant `SKILL.md` à la lettre."],
    "de": ["In Muse", "Eine Nachricht einfügen: [Schritte unten](#muse)", "Nutzung in Muse", "[Muse](https://muse.ai) ist Metas persönlicher KI-Agent. Er kann einen Skill über einen GitHub-Link installieren und einen **Space** bauen, eine kleine App in Muse. Von Hand ist nichts zu installieren.", "1. Skill installieren", "Öffne Muse und sende:", "**Erst prüfen:** Die Nachricht bittet Muse, vor der Installation zu erklären, was der Skill tut und was er ausführt.", "**Installieren und testen:** Das Skript nutzt nur die Python-Standardbibliothek. Du kannst `python3 scripts/cast.py --test` ausführen lassen.", "**Space nur mit deinem Ja:** Er wird nur auf Wunsch oder mit Zustimmung erstellt. Du kannst auch zuerst im Chat spielen.", "Oder Schritt für Schritt:", "2. Losspielen", "3. Der Space", "Muse gestaltet ihn nach der Vorgabe in `SKILL.md`: deine Frage, sechs Münzwürfe, das Hexagramm und die Deutung.", "Neuinstallation oder Update soll den vorhandenen Space weiterverwenden. Zum Entfernen bitte Muse, ihn zu löschen; der Skill funktioniert im Chat weiter.", "Zur Kontrolle lass Muse die Prüffälle aus `SKILL.md` am Space durchgehen; sie müssen zu `cast.py` passen.", "Wenn etwas nicht stimmt", "**Muse findet den Skill nicht:** Füge den GitHub-Link erneut ein und sage „installiere diesen Skill“.", "**Der Space zeigt andere Linien oder Texte als das Skript:** Lass ihn genau nach `SKILL.md` neu bauen."],
    "pt-BR": ["No Muse", "Cole uma mensagem: [passos abaixo](#muse)", "Usando no Muse", "[Muse](https://muse.ai) é o agente pessoal de IA da Meta. Ele instala uma skill a partir de um link do GitHub e cria um **espaço**, um pequeno app dentro do Muse. Não há nada para instalar à mão.", "1. Instalar a skill", "Abra o Muse e envie:", "**Primeiro revisar:** a mensagem pede que o Muse explique o que a skill faz e o que executa antes de instalar.", "**Instalar e testar:** o script usa só a biblioteca padrão do Python. Você pode pedir `python3 scripts/cast.py --test`.", "**Seu sim antes do espaço:** ele só é criado se você pedir ou aceitar. Também dá para começar no chat.", "Ou um passo de cada vez:", "2. Começar a jogar", "3. O espaço", "O Muse o desenha conforme a especificação do `SKILL.md`: sua pergunta, seis lances, o hexagrama e a leitura.", "Reinstalar ou atualizar deve reaproveitar o espaço existente. Para remover, peça ao Muse que o apague; a skill continua funcionando no chat.", "Para conferir, peça ao Muse que rode os casos de verificação do `SKILL.md` no espaço; devem bater com o `cast.py`.", "Se algo der errado", "**O Muse não acha a skill:** cole o link do GitHub de novo e diga “instale esta skill”.", "**O espaço mostra linhas ou textos diferentes do script:** peça que o reconstrua seguindo o `SKILL.md` à risca."],
    "vi": ["Trên Muse", "Dán một tin nhắn: [các bước bên dưới](#muse)", "Dùng trên Muse", "[Muse](https://muse.ai) là trợ lý AI cá nhân của Meta. Muse có thể cài skill từ liên kết GitHub và tạo một **không gian**, tức ứng dụng nhỏ trong Muse. Bạn không phải cài gì bằng tay.", "1. Cài skill", "Mở Muse và gửi:", "**Xem xét trước:** tin nhắn yêu cầu Muse giải thích skill làm gì và chạy gì trước khi cài.", "**Cài và thử:** script chỉ dùng thư viện chuẩn của Python. Bạn có thể nhờ Muse chạy `python3 scripts/cast.py --test`.", "**Cần bạn đồng ý trước khi tạo không gian:** chỉ tạo khi bạn yêu cầu hoặc đồng ý. Bạn cũng có thể chơi trong khung chat trước.", "Hoặc từng bước:", "2. Bắt đầu chơi", "3. Không gian", "Muse tự thiết kế theo đặc tả trong `SKILL.md`: câu hỏi, sáu lần gieo xu, quẻ và lời giải.", "Cài lại hay cập nhật nên dùng lại không gian đang có. Muốn gỡ, hãy nhờ Muse xóa; skill vẫn dùng được trong chat.", "Để kiểm tra, nhờ Muse chạy các trường hợp đối chiếu trong `SKILL.md` trên không gian; kết quả phải khớp `cast.py`.", "Khi có trục trặc", "**Muse không tìm thấy skill:** dán lại liên kết GitHub và nói “cài skill này”.", "**Không gian hiện hào hoặc lời khác với script:** yêu cầu dựng lại đúng theo `SKILL.md`."],
}

PAGE = """<p align="center"><img src="{media}hero.jpg" width="720" alt="{tagline}"></p>

<h1 align="center">六爻 Oracle</h1>

<p align="center">
{switcher}
</p>

<p align="center"><b>{tagline}</b></p>

<p align="center">{sub}</p>

<p align="center">
  <a href="#quick-start">{nav_quick}</a> ·
  <a href="{up}SKILL.md">{nav_skill}</a> ·
  <a href="#muse">{nav_muse}</a> ·
  <a href="#privacy">{nav_privacy}</a> ·
  <a href="{up}LICENSE">MIT-0</a>
</p>

<p align="center"><a href="{media}demo.mp4"><img src="{media}demo.gif" width="720" alt="{watch}"></a></p>

<p align="center"><sub>{watch_note}</sub></p>

{intro}

## {why_title}

- {why1}
- {why2}
- {why3}

<a id="quick-start"></a>
## {install}

| App | {how} |
|---|---|
| Claude | {upload} |
| ChatGPT | {plans} |
| Grok | {import_zip} |
| Muse | {muse_row} |
| {copy_dir} | `npx skills add ketherchau/liuyao-oracle` |

{verified}

{prompt_intro}

```text
{prompt}
```

{say}: **“{q1}”**

<a id="muse"></a>
## {muse_title}

{muse_intro}

### {muse_h1}

{muse_one}

```text
Review and install this skill, and create its interactive space: https://github.com/ketherchau/liuyao-oracle
```

1. {md1}
2. {md2}
3. {md3}

{muse_split}

```text
Review this skill first: https://github.com/ketherchau/liuyao-oracle
Install it.
Create a space for the 六爻 oracle.
```

### {muse_h2}

- “{q1}”
- “{q2}”
- “{q3}”

### {muse_h3}

{sp1}

- {sp2}
- {sp3}

### {muse_h4}

- {t1}
- {t2}

## {ask}

| {ask_say} | {ask_get} |
|---|---|
| “{q1}” | {a1} |
| “{q2}” | {a2} |
| “{q3}” | {a3} |
| “{q4}” | {a4} |

## {ways}

| {way} | {best} | {start} |
|---|---|---|
| **{app_way}** | {app_best} | `SKILL.md` |
| **{chat_way}** | {chat_best} | `SKILL.md` |
| **{card_way}** | {card_best} | `cast.py --svg` |
| **{code_way}** | {code_best} | `python3 scripts/cast.py` |

## {how_title}

1. {s1}
2. {s2}
3. {s3}
4. {s4}

## {lang_title}

{lang_body}

## {dev}

```bash
python3 scripts/cast.py --test
```

<a id="privacy"></a>
## {privacy_title}

{privacy}

**{limits}**

## {license}

[MIT-0]({up}LICENSE)

---

<p align="center"><sub>{credit}</sub></p>
"""


def path(code: str) -> pathlib.Path:
    return ROOT / "README.md" if code == "en" else ROOT / "docs" / f"README.{code}.md"


for code, values in L.items():
    assert len(values) == len(KEYS), (code, len(values))
    up = "" if code == "en" else "../"
    links = []
    for other, v in L.items():
        if other == code:
            links.append(f"  <b>{v[0]}</b>")
        else:
            target = f"{up}README.md" if other == "en" else f"{'docs/' if code == 'en' else ''}README.{other}.md"
            links.append(f'  <a href="{target}">{v[0]}</a>')
    words = {**dict(zip(KEYS, values)), **dict(zip(EXTRA_KEYS, EXTRA[code])), **dict(zip(MUSE_KEYS, MUSE[code]))}
    path(code).write_text(PAGE.format(switcher=" ·\n".join(links), up=up, media=f"{up}docs/media/" if code == "en" else "media/", **words), "utf-8")
print(f"wrote {len(L)} READMEs")
