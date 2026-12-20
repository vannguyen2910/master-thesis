# _ai: step cards and scripts for the AI

This folder holds two things. **Step cards** (`.md` files): they define the AI-assisted process as files, so the AI tool can read them and the process is stored with the case. Each file is one workflow, made of ordered steps, and each step states who does it (the AI or you), which files to read and where to write.

## Cards

| Workflow | Stage | When to use | Status |
|---|---|---|---|
| [`competitor-analysis.md`](competitor-analysis.md) | Discover | When you need to know what competitors are doing | Draft, not tried much yet |
| [`user-voice-synthesis.md`](user-voice-synthesis.md) | Discover | When you have user quotes or interviews to synthesise | Draft, not tried much yet |
| [`add-insights.md`](add-insights.md) | Discover, Test | When there is a new research document (interview, survey, test result) to turn into items | Draft |
| [`refresh-hub.md`](refresh-hub.md) | All stages | When you want the AI to review where items are unlinked or missing | Draft |
| [`add-media.md`](add-media.md) | All stages | When you have images, video, PDFs or documents to put into the report | Draft |
| [`export-hub.md`](export-hub.md) | All stages | When you need to view the hub in a browser or send it to someone | Draft |

**Scripts** (`.py` files): `export-hub.py` builds the `index.html` report, and `serve-hub.py` shows the report as soon as you save a file. You usually ask the AI to run them rather than opening them yourself.

Cards for Frame, Explore, Prototype and Test will be added. You can add your own cards by following the guide below.

## How to run a step

1. Open the whole case folder in the AI tool. The tool reads `AGENTS.md` at the root by itself.
2. Commit first (if you use Git), so you can go back.
3. Nói với tool: *"Chạy step 5 của `_ai/user-voice-synthesis.md`."*
4. Read the result, then check it yourself at the next step. A step marked **(YOU)** is the part you still do yourself.

## Card format

Each step has fixed lines:

| Line | Meaning |
|---|---|
| **Who** | `YOU` hoặc `AI` |
| **Input** | The files this step may read, and only those |
| **Instruction** | The instruction given to the AI (only on AI steps) |
| **Output** | The section or file that is written |
| **Check** | What you check before moving to the next step |
| **Failure sign** | A sign that this step has gone wrong |

## Add your own workflow

Copy a card, rename it, and keep the fixed lines above. Each workflow should have at most 8 steps, one working file, and two rules: the AI returns only its own section, and the AI's draft is always kept apart from the version you have checked.
