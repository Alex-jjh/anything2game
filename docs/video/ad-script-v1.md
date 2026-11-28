# Ad script v1: "Lin vs The Summary" (about 1:45; a 60 s cut at the end)

**Scope**: a draft of the advertisement for Component 1, Part 1 (purpose, target users, related work, creative form). The course allows AI help with the advertisement, but **AI voice-over and AI avatars are forbidden in every part of the video**: every voice and face is a team member. The Part 2 demo must be the team's own work. This draft is a starting point for the team to rewrite.

**One-line idea**: a student loses face because she trusted an AI summary. She gets her revenge by turning the paper into a game, where the overclaiming summary is the villain she cross-examines.

**Cast**: Lin (the student), a professor, a classmate (who is also the voice of "The Summary"), and an off-screen narrator. All four are team members.
**Props**: a phone with the debug APK (with the bundled papers, see README "Demo build"), a laptop for the group chat, a seminar room, a metro/bus seat, the canteen queue.
**Tone**: deadpan comedy. Short cuts, sound effects (crickets, a stamp "thunk", a phone buzz), no long talking heads.

## Shot list

| # | Time | Scene / pain point | What we see | Spoken line (ZH) / subtitle (EN) | On-screen text | App screen to record |
|---|---|---|---|---|---|---|
| 1 | 0:00–0:08 | **Cold open: the 23:58 message.** Assigned reading arrives at the worst time. | Lin in bed. The phone buzzes. Group chat: "明天组会，论文大家都读了吧？😊" and an 18-page PDF. Slow zoom on Lin's face. | (no line, just a gulp) | "23:58 · 18 页" | — |
| 2 | 0:08–0:18 | **Pain 1: reading a PDF on a phone is miserable.** | Lin pinch-zooms, loses the line, zooms again. Time-lapse: 00:30, 01:10. She falls asleep with the phone on her face. | Narrator: "手机上读 PDF，就像用吸管喝火锅。" / "Reading a PDF on a phone is like eating hotpot through a straw." | — | — |
| 3 | 0:18–0:30 | **Pain 2: an AI summary feels like learning, and it overclaims.** | Morning. Lin pastes the paper into a generic AI chat. A confident summary pours out. She nods, satisfied. | Lin: "稳了。" / "Nailed it." | "AI 摘要 ✓ 看起来懂了" | (a generic chat screen, no brand) |
| 4 | 0:30–0:45 | **The punchline: the seminar.** | Professor: "Lin, what does the paper actually show?" Lin, reading off her phone: "它证明了 Transformer 在**很多** NLP 基准上都更好！" The professor pauses: "…它只测了两个翻译任务。" Crickets. A classmate slowly turns to look at her. | as written; EN subtitles | "说过头了。" / "Overclaimed." | — |
| 5 | 0:45–0:52 | **The turn.** | Metro. Lin taps Share on the PDF, then Anything2Game. Her character (Mochi) pops up. The Space map appears: units and a "开始" bubble. | Narrator: "要读的东西，五分钟玩一关。" / "Anything you have to read, playable in five minutes." | logo sting | Share sheet, then Spaces map (`docs/design/screens/spaces-map/s1_*`) |
| 6 | 0:52–1:02 | **Feature: explained, with the page.** | Aya explains in the visual-novel scene. Lin taps "第 2 页". The **real PDF page** opens with the sentence highlighted. | Lin (impressed whisper): "它还告诉我在哪一页……" / "It even shows me the page…" | "每句话，都指回原文" | Explainer, then source viewer (real PDF) |
| 7 | 1:02–1:15 | **Feature: revenge on The Summary (Case frame).** | The suspect "The Summary" (voiced by the classmate in a smug tone) says: "这篇论文证明了它在很多基准上都更好。" Lin narrows her eyes, **holds to object**, and the button fills. **OVERCLAIM stamp** (thunk, a short slow-mo). Mochi does the objection pose. | Lin: "异议！" / "Objection!" Summary: "……告辞。" / "…I'll see myself out." | "揪出说过头的 AI" | Case cross-exam, hold to object, stamp (`docs/design/screens/hero-flow.png`) |
| 8 | 1:15–1:25 | **Feature: built for the phone.** Quick montage, 3 shots of about 3 s each. | (a) One hand on the metro pole, the other drags a card into a bin; a haptic buzz shows as a small shake effect. (b) Canteen queue: Playground "追捕搞砸构建的提交", 3 stars just as the queue reaches her. (c) Night: the home screen says "明天复习 1 题", with no streak guilt. | Narrator: "地铁上、排队时、睡前，一只手就够。" / "On the metro, in a queue, before bed. One hand is enough." | "拖一拖 · 震一震 · 离线也能玩" | Drag sort, Playground git bisect, Me |
| 9 | 1:25–1:38 | **Payoff: the next seminar.** | Same professor, a new paper. "Lin?" Lin, without her phone: "第 6 页 Table 2——自注意力每层是常数步的顺序操作，但它只在翻译上验证过。" The professor nods slowly, impressed. The classmate whispers: "你什么时候读的？" Lin: "地铁上。顺便破了个案。" | as written | — | — |
| 10 | 1:38–1:45 | **End card.** | The app logo, Mochi / Pip / Kumo waving, and the three tabs flashing (Spaces map, Playground tiles, Me). | Narrator: "Anything2Game。别只让 AI 替你读。" / "Don't let AI read for you. Play it." | "Anything2Game · 每个答案都指回原文" · small print: "演示内容为预生成示例" | Spaces / Playground / Me |

## What each beat proves (for the marking scheme)

| Marking point | Where it shows |
|---|---|
| **Purpose / vision** | Shots 4 → 5: summaries make you *feel* you read it, and we make you actually know it, with the page as proof. The end-card line. |
| **Target users** | University students with assigned readings and fragmented time (shots 1, 2, 8). |
| **Related work and what makes us stand out** | Shot 3 is the generic AI summary: it is consumed, it is uncited, and it overclaims. Shots 6–7 are the difference: cited explanation and a game where you catch the overclaim. (Paper2Galgame and NotebookLM are named in the demo part, not mocked in the ad.) |
| **Creative form** | Comedy with a villain. The Summary is played by a classmate, so it is a face, not an AI avatar. |
| **Mobile-specific** | Share sheet, one-handed drag, haptics, offline, the review reminder (shots 5, 8). |

## 60-second cut

Shots 1 (0:00–0:05) → 4 (0:05–0:18, shortened to the line and the crickets) → 5 (0:18–0:23) → 6 (0:23–0:30) → 7 (0:30–0:42) → 8b only (0:42–0:48) → 9, the last two lines (0:48–0:55) → 10 (0:55–1:00).

## Filming notes

- **Build:** record the app on a real phone from a debug build that has the real papers. Check the boxed summary at the end of `assembleDebug`, or build with `-Pa2g.samplePdfs=required`. Shot 6 must show the real PDF page.
- **Profile:** use the sample student **Lin** (Continue as Lin), so the map is part-way done and the Case is ready. Clear "Pause when I'm walking" for the metro shot, or leave it off (the default).
- **Screen recording:** use screen recording, not filming the screen, for shots 5–8. Cut in the phone frame in editing.
- **Voices:** the narrator and The Summary are recorded by team members. No text-to-speech, and no AI faces.
- **Copyright:** show only short quotes from the papers (one highlighted sentence). Never scroll through whole pages.
- **Honesty:** the small print "演示内容为预生成示例 / demo content is pre-generated" stays on the end card. Do not show live generation.
- **Sound:** keep music low under the dialogue. The stamp thunk and the haptic buzz are the only loud effects.

## Alternative scenes (swap in if a location is hard)

- **Exam-eve version** (instead of the seminar): the group chat says "明天小测考这一章". Lin fails the "real-world" question, then aces it after playing *The revision planner* and the Case.
- **Group-project version:** a teammate's 40-page slide deck. Shot 8a becomes dragging slides' key steps into order (Order mechanic).
- **Bilingual gag:** Lin reads the Chinese course *间隔重复* in Chinese, switches the phone to English, and the same progress continues. That shows one route in two languages.
