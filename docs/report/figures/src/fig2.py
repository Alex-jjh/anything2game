import sys; sys.path.insert(0, ".")
from svg import Svg
C = dict(ui=("#e8f1fb", "#2f6db5"), vm=("#e6f6f6", "#1f8a8a"), data=("#e9f6ea", "#2e7d32"),
         eng=("#fff4e5", "#d17a00"), con=("#f1eafa", "#6a3fb5"), plat=("#f2f2f2", "#666"))
s = Svg(1100, 720)
s.text(550, 28, "Anything2Game Android app: components and layers", size=17, weight="bold")

def band(x, y, w, h, title, c):
    s.rect(x, y, w, h, fill=c[0], stroke=c[1], rx=10, sw=1.8)
    s.text(x + 12, y + 20, title, size=13, weight="bold", anchor="start", color=c[1])

# UI
band(20, 45, 800, 150, "UI · Jetpack Compose (:android:app)", C["ui"])
ui = [("Spaces", ["learning map (RouteMap)", "explainer (visual novel)", "Materials list"]),
      ("Practice", ["frames: Classic / Case /", "Rookie / Escape;", "swipe · sort · order", "· cross-exam"]),
      ("Playground", ["10 pixel concept games", "Quick look intro", "+ Add a game (demo)"]),
      ("Me", ["profiles (Lin / guest)", "character, progress", "pause when walking"]),
      ("Source viewer", ["original PDF page", "or labelled text", "(one viewer everywhere)"])]
for i, (t, b) in enumerate(ui):
    s.box(32 + i * 157, 72, 148, 110, t, b, "#fff", C["ui"][1], tsize=12.5, bsize=10.5, sw=1.2)

# VM
band(20, 210, 800, 70, "State · ViewModels + composition root", C["vm"])
s.text(420, 254, "SpaceViewModel · PlayViewModel · GameViewModel · LibraryViewModel · ImportViewModel · TutorViewModel   |   AppDependencies, per-profile UserScope",
       size=11, color="#1a1a1a")

# Data
band(20, 295, 520, 225, "Data (:android:app)", C["data"])
s.box(35, 323, 240, 120, "ContentLibrary", ["one list of content packs from:", "• bundled assets (.a2gpack)", "• installed / imported files", "• our server (ApiTransport)"],
      "#fff", C["data"][1], tsize=12.5, bsize=10.5, sw=1.2)
s.box(285, 323, 240, 120, "SourceLibrary", ["finds the original for a page:", "imported PDF → attached PDF", "→ bundled demo PDF", "→ else extracted text"],
      "#fff", C["data"][1], tsize=12.5, bsize=10.5, sw=1.2)
s.box(35, 452, 490, 58, "Progress and settings, per profile", ["JSON files in app-private storage (atomic writes) + SharedPreferences"],
      "#fff", C["data"][1], tsize=12.5, bsize=10.5, sw=1.2)

# Engine
band(555, 295, 265, 225, "Engine · pure Kotlin (:android:engine)", C["eng"])
s.lines(570, 338, ["LevelSession: step state machine,", "   resumes after rotation / restart",
                   "GameRuntime: partition, allocation", "Graders, Mastery, ProgressProjection",
                   "ContextPolicy: when to pause", "Ports: interfaces the app implements",
                   "No Android imports → also runs", "   on the server and in JVM tests"],
        size=11, anchor="start", gap=21)

# Contract
band(20, 535, 800, 85, "Contract · shared with the server (:contract)", C["con"])
s.text(420, 572, "DTOs: LearningPackage · FrameOverlay · GameSpec · LearningPath · TutorScript   |   validators", size=11.5)
s.text(420, 596, "PackCodec: .a2gpack = zip with manifest + SHA-256; the same format for presets, server output and imports", size=11.5)

# Platform
band(840, 45, 245, 575, "Android platform", C["plat"])
plat = [("Intents", ["Share sheet / Open with", "→ import a PDF"]),
        ("PdfRenderer", ["draws the original page"]),
        ("Haptics", ["confirm, reject, long press"]),
        ("Drag and drop", ["Compose gestures for", "Sort and Order"]),
        ("ContextSource", ["simulated today;", "Activity Recognition next"]),
        ("Network", ["HTTPS to our server only;", "no model SDK or key"])]
for i, (t, b) in enumerate(plat):
    s.box(852, 75 + i * 90, 221, 78, t, b, "#fff", C["plat"][1], tsize=12.5, bsize=10.5, sw=1.2)

# Server
s.box(840, 640, 245, 62, "Our server /v1 (Fig. 1)", ["packs, jobs, tutor; calls the models"], "#fff4e5", "#d17a00", tsize=12.5, bsize=10.5)

# arrows between layers
for x in (200, 420, 640):
    s.arrow([(x, 195), (x, 210)])
s.arrow([(270, 280), (270, 295)]); s.arrow([(690, 280), (690, 295)])
s.arrow([(280, 520), (280, 535)]); s.arrow([(690, 520), (690, 535)])
s.arrow([(540, 400), (555, 400)])
s.text(547, 388, "ports", size=10, italic=True, color="#444")
# platform links
s.arrow([(852, 115), (820, 115)])
s.text(830, 680, "ContentLibrary downloads packs here →", size=10.5, anchor="end", italic=True, color="#444")
s.arrow([(962, 615), (962, 640)])
s.text(20, 712, "Packs are data, not code: the app never runs generated code. Native Kotlin renderers interpret each mechanic type.",
       size=11.5, anchor="start", italic=True, color="#555")
open("fig2-android-components.svg", "w").write(s.svg())
