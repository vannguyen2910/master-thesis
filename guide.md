# Guide

## 1. What this workspace is, and who it is for

**What it is.** One folder for one product, where you and the AI tool work together. Documents, research, decisions and measured results each sit in the right place and link to each other, so the AI always has enough context.

**Who it is for.** A PM, designer, researcher, or someone building a product alone. No coding needed.

| You work in | For what |
|---|---|
| `work/` | Work you have done: analysis, wireframes, prototype |
| `insights/` | What you learned and decided, linked to user needs |
| `context/` | Background information the AI reads first |
| Left menu | For **viewing** only: built from the three folders above |

## 2. I have a new product or project

| Step | What to do | Say to the AI |
|---|---|---|
| 1 | Create the project (open the workspace folder with an AI tool) | `Create a new project named <project-name>` |
| 2 | Tell the AI about the product and users | `Help me fill in the background on the product and users. Ask me one question at a time.` |
| 3 | Write the project scope | `Help me write the scope: the business question, the outcome wanted, the main users.` |
| 4 | Add research data (anonymised) | `Draw insights from the file <file-name>. Propose first, do not create.` |
| 5 | View the hub | Double-click `index.html` in the project folder |

Then go through the stages:

| Stage | What you are doing |
|---|---|
| **Discover** | Understanding the problem and users |
| **Define** | Settling the problem most worth solving |
| **Develop** | Exploring solutions, drawing wireframes, building a prototype |
| **Deliver** | Testing with users and handing off |
| **Learn** | Reading the results after release |

## 3. I have a new task or piece of work

| I have | What to do | Say to the AI |
|---|---|---|
| A new interview or survey | Save the (anonymised) file into `work/` | `Draw insights from the file <file-name>. Propose first, do not create.` |
| Images, wireframes, a prototype | Drop them into a new folder in `work/` | `Add the files in the folder <folder-name> to the report.` |
| A design decision | No file needed first | `Record a decision: <one sentence>. It tests hypothesis H1. Reason: <...>. Not accepted yet.` |
| A new need or hypothesis | No file needed first | `Record a user need: <one sentence>. Impact <high/medium/low>, because <reason>.` |
| A result measured after launch | No file needed first | `Metric M1 measured <number> on <date>, the target was <...>. Verdict: <met / not met>.` |

**How to choose the place:** work you have done goes in `work/`; what you learned and decided goes in `insights/`. Record each piece of information in one place only.

## 4. I want to view (preview) the hub

| Way | When | What to do |
|---|---|---|
| **Quick view** | You only need to look | Double-click `index.html` in the project folder: it opens in the browser, nothing to install |
| **View with auto-update** | You are editing files continuously | Say to the AI: *"Open a preview of the hub that updates when I save a file"*, then open the address it gives |
| **Send to others** | Sharing | Say to the AI: *"Pack the report into a zip file to send"* |

The report changes only when it is rebuilt. Added a file and do not see it yet? Say to the AI: *"Rebuild the report"*, then reload the page.

## 5. Terms for working with AI

**Things in the workspace**

| Term | Meaning |
|---|---|
| **Hub** | The whole project folder and the `index.html` report that shows it |
| **Item** | A need, hypothesis, metric, decision, evidence or insight. Each item is one file in `insights/` |
| **Working file** | A working file in `work/` (e.g. `scope.md`) |
| **Step card** | A ready-made process for the AI to run (in `_ai/`). You do not need to name it: say what you need, and the AI picks the right process |
| **Context** | The files in `context/` that the AI reads first at every step |

**Words you say to the AI**

| You say | The AI understands |
|---|---|
| "Propose first, do not create" | List it for me to approve; write no file yet |
| "Anonymise" | Replace person names, company names and real figures with fake ones before giving them to the AI |
| "assumed" | Nobody has confirmed this figure yet |
| "Draft" / "verified" | Not checked / I have checked it |
| "Proposed" / "accepted" | A decision just proposed / approved |
| "Link it to H1" | Record a relation to item H1 (e.g. a decision that tests hypothesis H1) |
| "Rebuild the report" | Update the report from the current files, so menus and tables match the latest changes |

To understand more about how the workspace works, say to the AI: *"Explain to me how this workspace works."*
