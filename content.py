"""画面に出す内容。文言の変更は、まずこのファイルで行う。

日本語（ja）と英語（en）を必ず両方書く。片方だけだと、言語切り替えで表示が崩れる。
"""

TERMINAL = {"user": "yuki", "host": "portfolio", "path": "~"}
LANGUAGES = {"ja": "JA", "en": "EN"}

# ブラウザのタブ、検索結果、SNS で共有したときに表示される題名。
SITE_TITLE = "吉田 有希 | Portfolio"
# 公開先の URL。SNS で共有したときに、このページの正式な場所として使われる。
SITE_URL = "https://2y2y-ui.github.io/portfolio/"

# ページの説明文。検索結果や SNS で共有したときに表示される。
SITE_DESCRIPTION = (
    "吉田有希のポートフォリオ。武蔵野大学データサイエンス学部2年。"
    "ベンチャー企業でのエンジニアインターン、学内の学習支援活動で、何を考えて取り組み、何を学んだかをまとめています。"
)

PROFILE = {
    "name": {"ja": "吉田 有希（Yuki Yoshida）", "en": "Yuki Yoshida"},
    "role": {
        "ja": "武蔵野大学 データサイエンス学部2年 / エンジニア志望",
        "en": "Second-year student, Faculty of Data Science, Musashino University / Aspiring engineer",
    },
    "tagline": {
        "ja": "勉強会やLT会を自ら企画し、周りと学び合う場をつくりながら学習を続けています。",
        "en": "I organize study sessions and lightning talk events, creating places to learn with others as I keep learning.",
    },
    # about で表示する段落。1要素が1段落。
    "about": {
        "ja": [
            "ベンチャー企業のエンジニアインターンで、TypeScript/Next.jsを用いたWebアプリ開発と、"
            "AI/RAGを活用した社内ナレッジ活用の技術検討に関わっています。",
            "速く作るだけでなく、なぜ作るのか、どう確かめるのか、誰にどう説明するのかまで考えるエンジニアを目指しています。",
            "強みは、曖昧さを整理して、レビューできる形にすること。AIで実装速度が上がるからこそ、"
            "問いを立てる、必要な文脈を渡す、生成物を検証する、相手に伝わる粒度へ翻訳する、という人間側の責任を大切にしています。",
            "塾講師のアルバイトで培った、相手の理解度を観察して説明の抽象度を調整する力を、技術説明や要件整理に生かしています。",
            "大学では、コードや情報の基礎を学び合える場をつくるため、勉強会・課題相談会・LT会を自ら企画・運営しています。",
        ],
        "en": [
            "As an engineering intern at a startup, I work on web app development with TypeScript/Next.js "
            "and on evaluating AI/RAG for using internal knowledge.",
            "I aim to be an engineer who thinks beyond building fast: why we build it, how we verify it, "
            "and how to explain it to whom.",
            "My strength is turning ambiguity into something that can be reviewed. Because AI speeds up implementation, "
            "I value the human responsibilities: asking the right question, giving the right context, verifying the output, "
            "and translating it to a level the listener understands.",
            "From teaching at a cram school, I learned to observe how well someone understands and adjust how abstract "
            "my explanation is. I apply this to explaining technology and clarifying requirements.",
            "At university, I organize study groups, assignment consultation sessions and lightning talk events "
            "so that students can learn coding and IT fundamentals together.",
        ],
    },
}

# id はコマンド（cat <id>）で使うので、英小文字とハイフンだけにする。
# 技術名よりも「何を考えて、どう判断したか」と「学んだこと」を中心に書く。
# links の url は http / https のものだけがリンクになる。
PROJECTS = [
    {
        "id": "bio-strategy",
        "title": {"ja": "Bio-Strategy", "en": "Bio-Strategy"},
        "description": {
            "ja": "生体情報から学習のコンディションを数値化する個人研究・開発",
            "en": "Personal research project that scores study condition from biometric data",
        },
        "background": {
            "ja": "「勉強していても頭に内容が入ってこない」という学習上の非生産性を解消したいと考えました。"
            "既存の学習アプリは、学習時間の管理に偏っていると感じていました。",
            "en": "I wanted to solve the unproductive feeling of studying without absorbing anything. "
            "Existing study apps seemed to focus only on tracking study time.",
        },
        "thinking": {
            "ja": [
                "睡眠・水分・栄養などの生体情報から、脳のコンディションを数値化するモデルを考え、Reactのアプリとして実装",
                "当初は数値の可視化に力を入れたが、数値を見せるだけでは行動が変わりにくいと気づいた",
                "そこで、次に取るべき具体的な行動を提示するUXへ設計を変えた",
            ],
            "en": [
                "Designed a model that scores brain condition from sleep, hydration and nutrition, and built it as a React app",
                "At first I focused on visualizing the numbers, then realized that numbers alone rarely change behavior",
                "So I redesigned the UX to present the concrete next action to take",
            ],
        },
        "learned": {
            "ja": [
                "数値を見せることと、人が行動を変えることは別の問題だということ",
            ],
            "en": [
                "Showing numbers and getting people to change their behavior are separate problems",
            ],
        },
        "tech": ["React", "JavaScript", "PostgreSQL"],
        "links": [
            {"label": "Live", "url": "https://my-tokyo-university-app.vercel.app/"},
            {"label": "GitHub", "url": "https://github.com/2y2y-ui/my-tokyo-university-app"},
        ],
    },
    {
        "id": "intern-webapp",
        "title": {"ja": "Webアプリ開発（インターン）", "en": "Web App Development (Internship)"},
        "description": {
            "ja": "インターンでのWebアプリ開発（守秘義務のため抽象化）",
            "en": "Web app development during my internship (abstracted for confidentiality)",
        },
        "background": {
            "ja": "ベンチャー企業のエンジニアインターンで、TypeScript/Next.jsを用いたWebアプリ開発に参加しています。"
            "守秘義務に配慮し、具体的な業務内容は抽象化しています。",
            "en": "As an engineering intern at a startup, I take part in developing a web app with TypeScript/Next.js. "
            "Specific work is abstracted for confidentiality.",
        },
        "thinking": {
            "ja": [
                "要件や不具合をIssueとして書き起こし、担当Issueの実装からPull Requestの作成までを経験",
                "実装の前に既存のコードと仕様を読み、わからない点は周囲に相談しながら進める",
                "要望をそのまま画面にせず、利用者・入力データ・権限・判断結果の流れに分解して考える",
            ],
            "en": [
                "Wrote requirements and bugs as issues, then implemented assigned issues through to pull requests",
                "Read the existing code and specs before implementing, and asked teammates when something was unclear",
                "Broke requests down into users, input data, permissions and decisions instead of building screens as-is",
            ],
        },
        "learned": {
            "ja": [
                "わからなかったことを調べ、実装や説明を通じて理解を確かめながら進めること",
            ],
            "en": [
                "To look up what I do not understand, and confirm my understanding by implementing and explaining it",
            ],
        },
        "tech": ["TypeScript", "Next.js"],
        "links": [],
    },
    {
        "id": "rag-evaluation",
        "title": {"ja": "AI/RAG活用の技術検討（インターン）", "en": "AI/RAG Technical Evaluation (Internship)"},
        "description": {
            "ja": "社内ナレッジ活用に向けたRAGの技術検討",
            "en": "Evaluating RAG for internal knowledge use",
        },
        "background": {
            "ja": "インターンには当初コンサルタント志望で参加しましたが、技術的な裏付けのないAI提案は事業のリスクに直結すると感じ、"
            "自らエンジニア領域への挑戦を希望しました。その中で、社内ナレッジを活用するRAGシステムの検討に関わりました。",
            "en": "I joined the internship aiming to be a consultant, but felt that AI proposals without technical grounding "
            "put the business at risk, so I asked to move into engineering. There I took part in evaluating a RAG system for internal knowledge.",
        },
        "thinking": {
            "ja": [
                "社内文書は文脈が複雑で、標準的なRAGでは文脈が欠けて検索精度が落ちる可能性があるため、各チャンクに文脈を付与するContextual Retrievalを検討",
                "運用の負荷とデータの一貫性を重視し、PostgreSQL + pgvectorで検索をまとめる案を検討",
                "回答の品質だけでなく、APIコストの試算、権限、運用負荷も比較の軸にした",
            ],
            "en": [
                "Internal documents have complex context that standard RAG can lose, so I evaluated Contextual Retrieval, which adds context to each chunk",
                "Prioritizing operational load and data consistency, I evaluated consolidating search on PostgreSQL + pgvector",
                "Compared options not only on answer quality but also on estimated API cost, permissions and operational load",
            ],
        },
        "learned": {
            "ja": [
                "技術は「納得感」と「費用対効果」が伴って初めて価値を生むこと",
                "非エンジニアに説明するとき、塾講師で培った「相手の理解度を見ながら説明する力」が役立つこと",
            ],
            "en": [
                "Technology creates value only when it comes with buy-in and cost-effectiveness",
                "My teaching experience, adjusting explanations to the listener's understanding, helps when explaining to non-engineers",
            ],
        },
        "tech": ["RAG", "Contextual Retrieval", "PostgreSQL", "pgvector"],
        "links": [],
    },
    {
        "id": "diff-review-article",
        "title": {
            "ja": "AIにコードを任せたあと、人は何を見るべきか",
            "en": "What Should Humans Check After Letting AI Write Code?",
        },
        "description": {
            "ja": "AI生成コードのdiffを確認する手順をまとめたQiita記事",
            "en": "A Qiita article on how to review diffs of AI-generated code",
        },
        "background": {
            "ja": "AIが書いたコードを、自分の成果物として説明できるようにするには何を確認すべきか。自分が感じたことをメモとして残しておきたいと思い、記事にまとめました（2026年7月投稿）。",
            "en": "What should I check so that I can explain AI-written code as my own work? I wanted to keep a note of what I had felt, so I wrote it up as an article (July 2026, in Japanese).",
        },
        "thinking": {
            "ja": [
                "diffを、仕様・安全性・保守性・テストの観点から確認する手順として整理",
                "学生や初学者でも使えるよう、diffを見る順序を実務的な観点に分解",
            ],
            "en": [
                "Organized the review of a diff into steps covering specification, safety, maintainability and testing",
                "Broke the order of reading a diff into practical viewpoints that students and beginners can use",
            ],
        },
        "learned": {
            "ja": [
                "AIを使う時代に必要な「生成されたあとに確かめる力」を、自分の学習テーマとして言葉にできた",
            ],
            "en": [
                "I put into words my own learning theme: the ability to verify code after it has been generated",
            ],
        },
        "tech": ["Git", "Code Review"],
        "links": [
            {"label": "Qiita", "url": "https://qiita.com/2-2/items/6339f85bb105c3a8d1e8"},
        ],
    },
]

# 活動・実績。開発以外の取り組みも、考えたことと学んだことを中心に書く。
ACTIVITIES = [
    {
        "period": {"ja": "2025年度後期 - 現在", "en": "Second semester of AY2025 - Present"},
        "title": {"ja": "学内の学習支援活動（勉強会・課題相談会・LT会）", "en": "Peer learning support at my university"},
        "background": {
            "ja": "周囲でAIを使って課題に取り組む機会が増える中、基礎知識を自分で理解する機会も必要だと感じ、"
            "コードや情報の基礎を学び合える場を自ら企画しました。教授や先輩、大学の事務、同級生の協力を得て運営しています。",
            "en": "As more classmates used AI to work on assignments, I felt we also needed chances to understand the basics ourselves, "
            "so I started spaces to learn coding and IT fundamentals together, run with help from professors, senior students, university staff and classmates.",
        },
        "thinking": {
            "ja": [
                "研究室の一角を借りて勉強会を始め、毎週水曜・金曜に開催日を固定して参加しやすくした",
                "1年生の参加がなかったため本人たちに話を聞くと、授業の課題に追われているという声があった",
                "そこで2026年度からプログラミングの授業のSA（スチューデント・アシスタント）を務め、授業後に同じ教室で課題相談会を開くようにした",
                "AIに聞けば答えが出る今だからこそ、答えそのものではなく、答えにつながる知識や考え方を伝える形にした",
                "難しい課題が出た回には1年生が10数人集まるため、2〜4年生に声をかけてサポート役を用意している",
                "2026年7月にテーマ自由のLT会を企画・運営し、約10人が参加、6人以上が登壇した",
            ],
            "en": [
                "Started a study group in a corner of a lab, fixed on Wednesdays and Fridays so people could join without checking",
                "First-year students were not coming, so I asked them why and heard they were busy keeping up with assignments",
                "From 2026 I became a student assistant for a programming class and hold consultation sessions in the same room after class",
                "Because AI can give answers instantly, I share the knowledge and way of thinking that lead to the answer, not the answer itself",
                "When a hard assignment comes out, a dozen or so first-years attend, so I ask second- to fourth-years to help",
                "In July 2026 I organized a free-topic lightning talk event with about 10 attendees and 6+ speakers",
            ],
        },
        "learned": {
            "ja": [
                "場をつくっても届かない相手がいるときは、本人に話を聞くと次の打ち手が見えること",
                "自分の知らない分野に興味を持つ人の話を聞き、新しい分野を知れたこと",
            ],
            "en": [
                "When a space does not reach the people it is for, asking them directly shows the next step",
                "Listening to people interested in fields I did not know introduced me to new areas",
            ],
        },
    },
]

# ハッカソンの参加歴。出典: engineer-portfolio の achievements/hackathon.md（2026-11-17 本人回答）。
# 回ごとに「自分の課題 → 意識した行動 → 結果と次への学び」の順で並べる。
HACKATHONS = {
    "intro": {
        "ja": "2025年7月から2026年7月までに、ハッカソンへ4回参加しました。毎回、前回に見えた自分の課題を、次の参加の目標にしています。",
        "en": "From July 2025 to July 2026 I took part in four hackathons. Each time, I made the problem I found in the previous one my goal for the next.",
    },
    "events": [
        {
            "title": {"ja": "第1回 学内ハッカソン", "en": "#1 University hackathon"},
            "period": {"ja": "2025年7月頃", "en": "Around July 2025"},
            "motivation": {
                "ja": "授業で学んだことを、実際の開発で使えるか試したいと考えて参加しました。",
                "en": "I wanted to see whether what I had learned in class would work in real development.",
            },
            "actions": {
                "ja": ["授業で学んだ知識と、AIを使ったコーディングで開発に取り組んだ"],
                "en": ["Built the product with what I had learned in class, using AI for coding"],
            },
            "outcome": {
                "ja": [
                    "チーム内のコミュニケーション不足が、自分たちの大きな課題だと気づいた",
                    "この反省を、次の参加の目標にした",
                ],
                "en": [
                    "Realized that a lack of communication within the team was our biggest problem",
                    "Made this my goal for the next hackathon",
                ],
            },
        },
        {
            "title": {"ja": "第2回 技育祭ハッカソン", "en": "#2 Gikusai hackathon"},
            "period": {"ja": "2025年12月頃", "en": "Around December 2025"},
            "motivation": {
                "ja": "前回のコミュニケーション不足を改善するため、役割を分担してチームで進めることを目標にしました。",
                "en": "To fix the lack of communication from last time, I set the goal of dividing roles and working as a team.",
            },
            "actions": {
                "ja": [
                    "役割を分担し、自分はバックエンドを担当した（コードの生成にはAIを活用）",
                    "作り始める前の、課題の設定と解決策の検討に力を入れた",
                    "聞く人に共感してもらえる発表になるよう工夫した",
                ],
                "en": [
                    "Divided roles in the team and took the backend (using AI to generate code)",
                    "Focused on defining the problem and thinking through solutions before building",
                    "Worked on a presentation that the audience could relate to",
                ],
            },
            "outcome": {
                "ja": ["前回の課題だった役割分担を、実際に行うことができた"],
                "en": ["Put role division, the problem from last time, into practice"],
            },
        },
        {
            "title": {"ja": "第3回 GDGoC Japan Hackathon 2026", "en": "#3 GDGoC Japan Hackathon 2026"},
            "period": {"ja": "2026年2月頃", "en": "Around February 2026"},
            "motivation": {
                "ja": "インターンでの経験をきっかけに、初対面の人とも技術的な話し合いができるようになりたいと考えて参加しました。",
                "en": "My internship made me want to be able to discuss technical topics with people I had just met.",
            },
            "actions": {
                "ja": ["初対面のメンバーとブレインストーミングを行い、課題の定義と技術選定に取り組んだ"],
                "en": ["Brainstormed with teammates I had just met, and worked on defining the problem and choosing the technology"],
            },
            "outcome": {
                "ja": [
                    "チームの事情で、開発は課題の定義と技術選定の段階で止まり、完成には至らなかった",
                    "ブレインストーミングの進め方など、課題設定についての学びを得た",
                ],
                "en": [
                    "For team reasons, the project stopped at the problem definition and technology selection stage",
                    "Learned how to run a brainstorm and how to set a problem",
                ],
            },
        },
        {
            "title": {"ja": "第4回 学内ハッカソン（優秀賞）", "en": "#4 University hackathon (Excellence Award)"},
            "period": {"ja": "2026年7月頃", "en": "Around July 2026"},
            "motivation": {
                "ja": "これまでの3回で見えた、コミュニケーションと役割分担の課題を、チームの進め方に活かすことを目標に参加しました。",
                "en": "My goal was to apply what the first three hackathons taught me about communication and role division to how the team worked.",
            },
            "overview": {
                "ja": "学部の研究発表会（未来創造発表会）の運営を支える統合ポータルを、3人チームで企画・開発しました。"
                "サイト運営の属人化と、セキュリティを課題として扱いました。",
                "en": "In a team of three, we planned and built an integrated portal to support running our faculty's research presentation event. "
                "We addressed the site's dependence on specific people and its security.",
            },
            "actions": {
                "ja": [
                    "フィードバックの聞き取りに同行し、要望を直接聞いた",
                    "実装するタスクをIssueとして書き出し、役割を分担して作業を進めた",
                    "チームとして、現場へのヒアリングを踏まえ、完全な自動化ではなく、自動集計と手動調整を組み合わせる設計にした",
                    "チームとして、通信制の学生も参加しやすいよう、バーチャル会場を取り入れた",
                ],
                "en": [
                    "Joined the sessions to hear feedback and listened to requests directly",
                    "Wrote the implementation tasks as issues and divided the work among the team",
                    "As a team, based on interviews with the people running the event, combined automatic tallying with manual adjustment instead of full automation",
                    "As a team, added a virtual venue so that distance-learning students could take part more easily",
                ],
            },
            "feedback": {
                "ja": [
                    "実在する課題を捉え、現場の声を設計に反映した点が評価された",
                    "一方で、継続して運用するには、運用ドキュメント、権限設計、担当交代時の引き継ぎが必要だと指摘を受けた",
                ],
                "en": [
                    "Praised for tackling a real problem and reflecting the voices of the people running the event in the design",
                    "Also told that continued operation would need documentation, permission design and handover when people change",
                ],
            },
            "outcome": {
                "ja": [
                    "チームで優秀賞を受賞した",
                    "機能を作ることと、担当者が変わっても使い続けられる状態を作ることは別だと学んだ",
                    "運用と引き継ぎまで含めた設計を、今後の改善点として整理している",
                ],
                "en": [
                    "Our team won the Excellence Award",
                    "Learned that building features and making something people can keep using after the team changes are different things",
                    "Listed design that covers operation and handover as the next thing to improve",
                ],
            },
        },
    ],
}

EXPERIENCE = [
    {
        "period": {"ja": "2026.02 - 現在", "en": "Feb 2026 - Present"},
        "title": {"ja": "ベンチャー企業 / エンジニアインターン", "en": "Startup / Engineering intern"},
        "points": {
            "ja": [
                "TypeScript/Next.jsを用いたWebアプリ開発で、Issueの作成、担当Issueの実装、Pull Requestの作成を経験",
                "AI/RAGを活用した社内ナレッジ活用の技術検討に参加",
                "非エンジニアの方に、技術の意義や制約を伝わる言葉で説明",
            ],
            "en": [
                "On a TypeScript/Next.js web app, wrote issues, implemented assigned issues and opened pull requests",
                "Took part in evaluating AI/RAG for using internal knowledge",
                "Explained the value and limits of technology to non-engineers in words they could follow",
            ],
        },
    },
    {
        "period": {"ja": "2026年度前期 - 現在", "en": "First semester of AY2026 - Present"},
        "title": {"ja": "武蔵野大学 / SA（スチューデント・アシスタント）", "en": "Musashino University / Student assistant"},
        "points": {
            "ja": ["プログラミングの授業などで、学生の課題への取り組みをサポート"],
            "en": ["Support students with their assignments in programming and other classes"],
        },
    },
    {
        "title": {"ja": "集団塾講師（アルバイト）", "en": "Cram school teacher, group classes (part-time)"},
        "points": {
            "ja": [
                "生徒の理解度を観察し、つまずきの原因を基礎理解・問題文読解・復習サイクルなどに分解",
                "小テストや授業中の反応をもとに、説明方法と演習内容を継続的に改善",
            ],
            "en": [
                "Observed students' understanding and broke down the causes of their difficulties",
                "Continuously improved explanations and exercises based on quizzes and reactions in class",
            ],
        },
    },
]

# 作品・経歴で裏付けられるものだけを載せる。
SKILLS = [
    {
        "category": "Frontend",
        "items": {
            "ja": "TypeScript、Next.js、React、JavaScript、HTML、CSS",
            "en": "TypeScript, Next.js, React, JavaScript, HTML, CSS",
        },
    },
    {
        "category": "AI / RAG",
        "items": {
            "ja": "RAGの技術検討（Contextual Retrieval、pgvector）、APIコストの試算",
            "en": "Evaluating RAG (Contextual Retrieval, pgvector), estimating API cost",
        },
    },
    {
        "category": "Database",
        "items": {"ja": "PostgreSQL", "en": "PostgreSQL"},
    },
    {
        "category": "Practice",
        "items": {
            "ja": "Issueの作成、Pull Requestの作成、AI生成コードのdiffレビュー",
            "en": "Writing issues and pull requests, reviewing diffs of AI-generated code",
        },
    },
    {
        "category": "Certification",
        "items": {
            "ja": "基本情報技術者試験 合格、応用情報技術者試験に向けて学習中",
            "en": "Passed the Fundamental Information Technology Engineer Exam; studying for the Applied exam",
        },
    },
]

CONTACT = {
    "links": [
        {"label": "GitHub", "url": "https://github.com/2y2y-ui"},
        {"label": "Qiita", "url": "https://qiita.com/2-2"},
    ],
    "note": {
        "ja": "ご連絡は、履歴書記載の連絡先よりお願いいたします。",
        "en": "To get in touch, please use the contact details on my resume.",
    },
}

# 辞書のキーは、JavaScript の getUiText() からも参照する。
UI_TEXT = {
    "ja": {
        "skip": "スキップ",
        "skipHint": "クリックかキー入力でスキップ",
        "handoffHint": "help でコマンドの一覧を表示します。下線の付いた文字は、クリックでも実行できます。",
        "notFound": "command not found: {command}",
        "notFoundHint": "{link} でコマンドの一覧が見られます。",
        "projectNotFound": "cat: {name}: 作品が見つかりません",
        "projectNotFoundHint": "{link} で作品の一覧が見られます。",
        "inputLabel": "コマンドを入力",
        "langToggle": "表示言語",
        "projectsHint": "cat <名前> で詳細を表示します。",
        "backgroundLabel": "背景",
        "thinkingLabel": "考えたこと・判断",
        "learnedLabel": "学んだこと",
        "motivationLabel": "参加の目的・自分の課題",
        "actionsLabel": "意識したこと・行動",
        "overviewLabel": "取り組んだ内容",
        "feedbackLabel": "審査員からの評価",
        "outcomeLabel": "結果と次への学び",
        "techLabel": "使った技術:",
        "linksLabel": "リンク:",
        "helpHint": "Tab で補完、↑↓ で入力の履歴を呼び出せます。",
        "help": {
            "help": "このコマンド一覧",
            "whoami": "名前と一言紹介",
            "about": "自己紹介",
            "ls projects": "作品の一覧",
            "cat <name>": "作品の詳細",
            "activities": "活動・実績",
            "hackathons": "ハッカソンの参加歴（4回）",
            "experience": "経歴",
            "skills": "スキル",
            "contact": "連絡先",
            "clear": "画面を消去",
        },
    },
    "en": {
        "skip": "Skip",
        "skipHint": "Click or press any key to skip",
        "handoffHint": "Type help to list the commands. Underlined text can also be clicked to run.",
        "notFound": "command not found: {command}",
        "notFoundHint": "Type {link} to see the list of commands.",
        "projectNotFound": "cat: {name}: No such project",
        "projectNotFoundHint": "Type {link} to list the projects.",
        "inputLabel": "Enter a command",
        "langToggle": "Language",
        "projectsHint": "Type cat <name> to see the details.",
        "backgroundLabel": "Background",
        "thinkingLabel": "What I thought and decided",
        "learnedLabel": "What I learned",
        "motivationLabel": "Why I joined / my own challenge",
        "actionsLabel": "What I focused on",
        "overviewLabel": "What we built",
        "feedbackLabel": "Feedback from the judges",
        "outcomeLabel": "Result and what I took forward",
        "techLabel": "Tech used:",
        "linksLabel": "Links:",
        "helpHint": "Press Tab to complete, and ↑↓ to recall previous input.",
        "help": {
            "help": "List these commands",
            "whoami": "Name and one-line intro",
            "about": "About me",
            "ls projects": "List projects",
            "cat <name>": "Show project details",
            "activities": "Activities",
            "hackathons": "Hackathons (4 events)",
            "experience": "Experience",
            "skills": "Skills",
            "contact": "Contact",
            "clear": "Clear the screen",
        },
    },
}
