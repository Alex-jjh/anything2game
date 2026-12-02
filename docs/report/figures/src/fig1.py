import sys; sys.path.insert(0, ".")
from svg import Svg
C = dict(client=("#e8f1fb", "#2f6db5"), edge=("#f1eafa", "#6a3fb5"), compute=("#fff4e5", "#d17a00"),
         data=("#e9f6ea", "#2e7d32"), sec=("#fdeeee", "#c0392b"), ext=("#f2f2f2", "#666"))
s = Svg(1100, 640)
s.text(550, 28, "Anything2Game backend on AWS (Terraform module aws-service)", size=17, weight="bold")
# phone
s.box(20, 255, 125, 120, "Android app", ["Kotlin + Compose", "no model key", "in the APK"], *C["client"])
# AWS cloud
s.rect(165, 45, 765, 560, fill="none", stroke="#d17a00", rx=12, dash="7,5", sw=1.8)
s.text(180, 66, "AWS cloud (one region)", size=13, weight="bold", anchor="start", color="#d17a00")
s.box(185, 255, 135, 120, "CloudFront", ["+ WAF", "rate limit,", "IP reputation", "(only public entry)"], *C["edge"])
# VPC
s.rect(340, 80, 400, 510, fill="#fbfbfb", stroke="#888", rx=10, dash="4,4")
s.text(355, 100, "VPC", size=13, weight="bold", anchor="start", color="#555")
s.box(440, 110, 200, 52, "Internal ALB", ["no public address"], *C["edge"], tsize=12.5, bsize=11)
# Fargate
s.rect(360, 185, 360, 300, fill=C["compute"][0], stroke=C["compute"][1], rx=10, sw=1.8)
s.text(540, 207, "ECS Fargate: Ktor server (one container)", size=13, weight="bold")
rows = [("API /v1", "install tokens / OIDC, quotas, owner checks"),
        ("Ingest", "PDFBox text per page → chunks c1…cn"),
        ("Job worker", "plan → level → validate + repair → publish"),
        ("Frames", "Case / Escape / Rookie / Companion overlays"),
        ("Ask / tutor", "retrieval over chunks + flash model"),
        ("LLM router", "tiers: compile · frame · flash")]
for i, (a, b) in enumerate(rows):
    y = 220 + i * 43
    s.rect(375, y, 330, 36, fill="#fff", stroke="#e0a64d", rx=6, sw=1.2)
    s.text(385, y + 23, a, size=12, weight="bold", anchor="start")
    s.text(475, y + 23, b, size=11, anchor="start", color="#333")
# DB
s.rect(355, 505, 370, 78, fill="#f4faf4", stroke="#2e7d32", rx=8, dash="4,3", sw=1.2)
s.text(367, 522, "private subnets", size=11, anchor="start", color="#2e7d32", italic=True)
s.box(440, 527, 200, 50, "RDS PostgreSQL", ["encrypted, not public"], *C["data"], tsize=12.5, bsize=11)
# side services
side = [("ECR", ["server image, scan on push"], C["ext"]), ("Secrets Manager", ["provider keys, DB password"], C["sec"]),
        ("Cognito", ["optional sign-in (OIDC)"], C["sec"]), ("CloudWatch Logs", ["JSON logs, budget alert"], C["ext"])]
for i, (t, b, c) in enumerate(side):
    y = 188 + i * 72
    s.box(760, y, 155, 56, t, b, *c, tsize=12.5, bsize=10.5)
    if t == "CloudWatch Logs":
        s.arrow([(720, y + 28), (760, y + 28)], dash="5,4")
    else:
        s.arrow([(760, y + 28), (720, y + 28)], dash="5,4")
# providers
s.box(955, 430, 135, 95, "Model providers", ["DeepSeek / Qwen /", "Gemini / Claude", "(configurable)"], *C["ext"], tsize=12.5, bsize=11)
# arrows
s.arrow([(145, 315), (185, 315)])
s.text(165, 300, "HTTPS", size=10.5, italic=True, color="#444")
s.arrow([(252, 255), (252, 136), (440, 136)])
s.text(300, 128, "VPC origin", size=10.5, italic=True, color="#444")
s.arrow([(540, 162), (540, 185)])
s.arrow([(540, 485), (540, 527)])
s.text(600, 500, "jobs = queue (leases),", size=10.5, italic=True, color="#444")
s.text(600, 513, "packages as jsonb", size=10.5, italic=True, color="#444")
s.arrow([(720, 478), (955, 478)])
s.text(838, 496, "HTTPS 443 out", size=10.5, italic=True, color="#444")
# footer
s.text(550, 628, "Written as IaC (Terraform), validated and scanned; not applied yet. Rough cost ≈ USD 60 / month; set running = false between demos.",
       size=11.5, color="#555", italic=True)
open("fig1-aws-architecture.svg", "w").write(s.svg())
