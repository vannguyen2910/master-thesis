# Principle checks

*Write this at the start of the Define stage. This is the set of principles used in **Heuristic Evaluation**: checking a design against Nielsen's 10 usability heuristics. Turn each principle into a yes/no question for your product. Add your organisation's own principles below, numbered from P11.*

## How to use

1. **Write yes/no questions for your product** in the last column of the table below. Each principle in the "Details" section has suggested questions: pick some, adapt them to your product, then write them into the table.
2. **Evaluate the design:** for each decision or screen, go through each question. A "no" is a violation.
3. **Record each violation with its severity** (0 to 4), following [Severity levels](severity-levels.md).
4. **Evaluate independently, then combine:** one person usually finds only part of the problems. If possible, ask 3 to 5 people to evaluate separately, then combine the results.
5. **Link back to the hub:** a decision that meets a principle gets `follows` pointing to it; a decision that violates one and that you accept gets `pulls_against` and a reason (see `_ai/how-the-hub-works.md`).

## Principle table

| ID | Principle | Yes/no check for my product |
|---|---|---|
| P1 | Visibility of system status | |
| P2 | Match between system and the real world | |
| P3 | User control and freedom | |
| P4 | Consistency and standards | |
| P5 | Error prevention | |
| P6 | Recognition rather than recall | |
| P7 | Flexibility and efficiency of use | |
| P8 | Aesthetic and minimalist design | |
| P9 | Help users recognise, diagnose and recover from errors | |
| P10 | Help and documentation | |
| P11 | (your organisation's own principle, if any) | |

---

# Details of the 10 heuristics

Each entry has four parts: **Means** (an explanation in plain words), **Ask when evaluating** (yes/no questions to copy into the table above), **Signs of a violation**, and **Example**.

## P1 · Visibility of system status

**Means:** the system always tells users what is going on, through timely and visible feedback. Users do not have to guess whether their action took effect.

**Ask when evaluating:**
- After each action, does the user see feedback at once (saved, sent, loading)?
- For anything that takes more than a few seconds, is progress or a processing state shown?
- Does the user know where they are in a multi-step process (which step out of how many)?
- Is the current state of an item (selected, off, confirmed) visible without opening it?

**Signs of a violation:** pressing a button and nothing happens; a blank page while loading; users pressing again and again because they are not sure the first press worked.

**Example:** a progress bar while a file uploads; a "Saved" label that appears after pressing Save; a "Step 2/4" indicator at the top of a form.

## P2 · Match between system and the real world

**Means:** the system speaks the user's language: words, concepts and an order familiar to them, not the system's internal terms.

**Ask when evaluating:**
- Do labels, buttons and messages use words that users really use (no internal jargon, error codes or technical names)?
- Is the order of steps the natural order of what the user is doing in real life?
- Do icons and metaphors resemble things users already know?
- Does information appear by the user's logic (for example by trip) rather than by the system's data structure?

**Signs of a violation:** users ask "what does this word mean?"; labels taken from database table names; unexplained abbreviations.

**Example:** using "Shopping cart" instead of "List of selected items"; showing saved credit cards like physical cards.

## P3 · User control and freedom

**Means:** users often click by mistake. They need a clearly marked "emergency exit" to leave an unwanted state, without going through a long process.

**Ask when evaluating:**
- Can users cancel or go back at every step of a process?
- Is there an undo for actions that are easy to get wrong?
- Can users leave an open window or mode without losing the work in progress?
- Can a delete or overwrite be reversed, or does it ask for confirmation first?

**Signs of a violation:** no Cancel button; the only way out is closing the whole app; a mistaken delete is gone for good.

**Example:** a "Deleted. Undo" message that stays for a few seconds; a Back button that keeps the data already entered.

## P4 · Consistency and standards

**Means:** the same thing looks and works the same everywhere. Users should not have to wonder whether two different words or actions mean the same. Follow the conventions of the platform and the industry.

**Ask when evaluating:**
- Does the same action have the same name and position on every screen?
- Do the same components (buttons, inputs, cards) have the same shape and behaviour?
- Does the product follow platform conventions (iOS, Android, web) for familiar things?
- Does a word always stand for the same concept?

**Signs of a violation:** "Save" on one screen but "Confirm" on another for the same job; two different kinds of primary button; an icon that has one meaning but is used for two jobs.

**Example:** the primary button is always at the bottom right and the same colour; the logo at the top left leads to the home page.

## P5 · Error prevention

**Means:** better than a clear error message is a design where the error does not happen. Remove situations that invite errors, or check and ask for confirmation before the user acts.

**Ask when evaluating:**
- For high-stakes actions (delete, pay, send), is there a confirmation step or a way to undo?
- Do inputs help users enter the right thing (format hints, sensible defaults, limits)?
- Does the system block invalid choices instead of letting users pick them and then showing an error?
- Are two easily confused actions placed far apart, or clearly different in form?

**Signs of a violation:** letting users enter a past date and only then saying "invalid date"; a Delete button next to the Save button in the same style.

**Example:** a date picker that disables dates that cannot be chosen; a Delete button in a warning colour that asks for confirmation.

## P6 · Recognition rather than recall

**Means:** reduce the load on memory. Put options, information and actions in plain view so users can recognise them, instead of having to remember them from the previous screen.

**Ask when evaluating:**
- Is the information needed for a step shown at that step (users do not have to remember it from the previous step)?
- Can users choose from a list instead of retyping from memory?
- Are actions and choices visible rather than hidden behind concealed gestures?
- If there is history or suggestion (recently used items, autofill), can users make use of it?

**Signs of a violation:** asking users to retype a code they saw on the previous screen; a function reachable only by a hidden gesture with no hint.

**Example:** showing recent searches; an order summary next to the payment step.

## P7 · Flexibility and efficiency of use

**Means:** the system serves both newcomers and experienced users. It has shortcuts, customisation and quick ways for frequent users, without confusing newcomers.

**Ask when evaluating:**
- Do experienced users have shortcuts (keyboard shortcuts, quick actions, bulk actions)?
- Does the system remember repeated choices, settings or data so users do not have to redo them?
- Can newcomers follow the full, clear path?
- Can users customise the parts they use often?

**Signs of a violation:** long-time users go through the same five steps every time; no way to handle many items at once.

**Example:** keyboard shortcuts for common actions; "buy again" from a previous order; multi-select.

## P8 · Aesthetic and minimalist design

**Means:** the interface carries no extra or barely relevant information. Every extra unit of information competes with the important information and makes it harder to see.

**Ask when evaluating:**
- Does each screen have one clear main task, and does it stand out from the rest?
- Does every element on the screen serve what the user is doing?
- Is the text short, and is rarely used information tucked away (expanded when needed)?
- Does decoration slow users down or make reading harder?

**Signs of a violation:** a screen full of text and buttons of equal weight; banners, popups and icons competing; long explanatory text that nobody reads.

**Example:** a payment screen that keeps only the necessary fields; advanced features behind a "More options" item.

## P9 · Help users recognise, diagnose and recover from errors

**Means:** error messages use plain language (no error codes), say precisely what the problem is, and constructively suggest a way to solve it.

**Ask when evaluating:**
- Is the error message written in plain words, with no error code or technical term?
- Does it say clearly what is wrong and where (pointing to the exact field or step)?
- Does it tell users what to do next, and is there a button to do it?
- Is the work users already entered kept, so they can correct it without starting over?

**Signs of a violation:** "An error occurred. Code 500."; an error in red at the top of the page that does not say which field is wrong; clearing the whole form after reporting an error.

**Example:** "This email is already in use. Sign in or use another email." with a Sign in button.

## P10 · Help and documentation

**Means:** it is best if the system can be used without explanation. But when needed, help must be easy to find, tied to the task at hand, give concrete steps and not be too long.

**Ask when evaluating:**
- Can users find help at the right moment and the right place (in context)?
- Is the help content searchable and organised by what users want to do, not by the feature structure?
- Does it have short, concrete, easy-to-follow steps?
- For things users meet for the first time, is there a short hint (onboarding, tips)?

**Signs of a violation:** help is a long PDF; users must leave the screen they are working on to find it; no way to search.

**Example:** a "?" icon next to a confusing field that opens a one-line explanation; searching the help centre by the task to be done.

---

# Sources

- Nielsen, J. (1994). *10 Usability Heuristics for User Interface Design.* Nielsen Norman Group. Nielsen refined this set of 10 heuristics in 1994 from an analysis of 249 usability problems; Nielsen Norman Group has updated the explanations since.
- Nielsen, J. (1994). *How to Conduct a Heuristic Evaluation.* Nielsen Norman Group.
- Nielsen, J., & Molich, R. (1990). *Heuristic evaluation of user interfaces.* Proceedings of ACM CHI'90.

The explanations and questions above are rewritten in plain words for immediate use in the project. When you need an exact quotation, read the original at Nielsen Norman Group.
