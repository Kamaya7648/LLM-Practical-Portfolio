# Lab 02: AI in Everyday Challenges

**Module:** PUSL 3205 Large Language Models and Generative AI
**Challenge:** Group 6 - The Plastic Problem (completed individually by Kamaya)
**Status:** Completed

## Objective
Apply an LLM to an everyday challenge faced by students, using it as a product-development partner, to practise critical thinking, problem solving and creativity, and to learn how AI can be applied in a real-world situation.

## The Challenge
Students regularly use disposable cups, bottles, food containers, shopping bags and other single-use plastic items. Many want to be more environmentally friendly, but convenience often wins. **Design a product that makes reducing plastic waste easier and more attractive for students.**

The lab sheet requires a **product concept, name, key features, target user and visual prototype/mock-up**, plus a **2-3 minute presentation** covering the problem, product, development process and how LLMs were used.

## Deliverables

| Requirement | Where to find it |
|---|---|
| Product concept | [activity-outcomes.md](group-activity/activity-outcomes.md#product-concept) |
| Name | **ReLoop**: "Use it, return it, loop it." |
| Key features | [activity-outcomes.md](group-activity/activity-outcomes.md#key-features) |
| Target user | [activity-outcomes.md](group-activity/activity-outcomes.md#target-user) |
| Visual prototype | [prototype-mockup.html](group-activity/prototype-mockup.html) and the `Prototype/` screenshots |
| How the LLM was used | [discussion-summary.md](group-activity/discussion-summary.md) and the `screenshots/` folder |
| Presentation | [ReLoop Lab 02 Presentation.pdf](Presentation/ReLoop%20Lab%2002%20Presentation.pdf) (8 slides with speaker notes) |

## My Product: ReLoop
ReLoop is a campus app built around a shared pool of reusable cups and food boxes, with an **Eco Points** reward system.

- **Borrow and return:** scan a QR code at the counter to borrow a cup or food box, and drop it back at any return point. The canteen washes and reuses it, so nobody has to carry or wash anything.
- **Snap & Earn:** post a photo as proof of a green action, checked by AI. **Reuse earns the most:** your own cup or bottle in use earns **+15**, plastic sorted into a recycling bin earns **+5**, up to **3 snaps a day**.
- **Challenges:** a daily challenge plus games and activities about stopping pollution (a bin-sorting game, a plastic quiz, campus clean-ups) earn extra points.
- **Tiered rewards:** a free canteen tea at **100 points**; after **500 points**, every extra point is spendable at popular food, coffee and clothing places, with offers from them (target partners such as Barista or Mimosa).
- **EcoAssist:** an LLM chat assistant suggests plastic-free swaps and sends reminders.

**Target user:** university students aged about 18-25 who buy food on campus every day, care about the environment but are short on time, are price-sensitive and always on their phones. Persona: *Nethmi Perera, 21, a second-year IT student who commutes by bus.*

## Visual Prototype
Four screens. The date is filled in automatically with today's date when the page opens.

![All four screens](Prototype/All%20screens.png)

| Screen | What it shows |
|---|---|
| ![Home](Prototype/Homepage.png) | **Home:** Eco Points and progress to the 500 goal, today's date, the weekly streak, the borrowed cup and items avoided this week |
| ![Challenges](Prototype/Challengespage.png) | **Challenges:** a daily challenge (+30) and games and activities about pollution: a sorting game (+20), a plastic quiz (+15) and a campus clean-up (+50) |
| ![Snap and Earn](Prototype/Snap%20and%20Earn%20page.png) | **Snap & Earn:** a camera view and AI photo check; reuse +15, recycling +5, 3 snaps a day |
| ![Rewards](Prototype/Rewardspage.png) | **Rewards:** the early reward at 100 points, 120 spendable points after the 500 goal, and partner offers |

Points, items and offers are illustrative. Partner brands are target partners, not confirmed.

## How I Used the LLM
I ran a structured nine-prompt conversation with an LLM, then used an LLM to build and refine the prototype and slides. Full details: [discussion-summary.md](group-activity/discussion-summary.md).

| Fig | Stage | Screenshots | What the LLM said | My decision |
|---|---|---|---|---|
| 01 | Understanding the problem | [view](screenshots/Figure%2001%5BLLM%20-%20problem%20barriers%5D.png) | Top 5 reasons students keep using plastic: no time, plastic by default, reusables are a hassle, nowhere to wash or refill, no reward | Core problem: make the green choice the easiest and most rewarding |
| 02 | Existing solutions | [view](screenshots/Figure%2002%5BLLM%20-%20existing%20solutions%5D.png) | Six existing schemes and why they fail; common gap: they put the effort on the student | Remove effort; many drop-off points on everyday routes |
| 03 | Brainstorming | [a](screenshots/Figure%2003a%5BLLM%20-%20ideas%5D.png), [b](screenshots/Figure%2003b%5BLLM%20-%20ideas%5D.png) | 8 ideas; strongest: SwapBox, Pre-Order & Bring, GreenPoints ID | Combine shared boxes with rewards |
| 04 | Scoring | [a](screenshots/Figure%2004a%5BLLM%20-%20idea%20scoring%5D.png), [b](screenshots/Figure%2004b%5BLLM%20-%20idea%20scoring%5D.png) | My idea scored 14/20; suggested counter scanning, rewards and a small pilot (15-16/20) | Accepted: scan at the counter, add rewards, pilot one canteen |
| 05 | Name and features | [view](screenshots/Figure%2005%5BLLM%20-%20name%20and%20features%5D.png) | 5 names and 6 features incl. an LLM assistant | Kept my own name, ReLoop; kept borrow, drop-off, rewards, LLM assistant |
| 06 | Target user | [a](screenshots/Figure%2006a%5BLLM%20-%20target%20user%5D.png), [b](screenshots/Figure%2006b%5BLLM%20-%20target%20user%5D.png) | Persona: Nethmi Perera, 21, commuting IT student | Every feature must save her time or reward her |
| 07 | Evaluating my ideas | [a](screenshots/Figure%2007a%5BLLM%20-%20Additional%20ideas%5D.png), [b](screenshots/Figure%2007b%5BLLM%20-%20Additional%20ideas%5D.png), [c](screenshots/Figure%2007c%5BLLM%20-%20Additional%20ideas%5D.png) | Warned that photo points could reward using plastic, the littering penalty is hard to enforce, and 500 points is a long wait | Reuse +15 / recycling +5, no penalty, 3 snaps a day, early reward at 100 points |
| 08 | Critique | [a](screenshots/Figure%2008a%5BLLM%20-%20critique%5D.png), [b](screenshots/Figure%2008b%5BLLM%20-%20critique%5D.png) | Student and canteen-manager risks; biggest: hygiene trust and washing cost | Built the risks table and pilot plan |
| 09 | Screen design | [a](screenshots/Figure%2009a%5BLLM%20-%20screen%20design%5D.png), [b](screenshots/Figure%2009b%5BLLM%20-%20screen%20design%5D.png) | What each of the four screens should show | Built the four screens; left out leaderboard and history for simplicity |

### The key moment: the LLM challenged my idea
My first points design gave +10 for any plastic photographed in a bin, deducted 20 points for littering and only rewarded students at 500 points. The LLM pointed out (Figure 07b and 07c) that this would reward buying more plastic, that a littering penalty needs surveillance, and that 500 points is a long wait. I kept the photo points and partner rewards but redesigned them: reuse earns three times more than recycling, there is no penalty, there is a daily limit, and there is an early reward at 100 points.

### Building the prototype
An LLM generated the mock-up in a visual style I chose. I found errors in its output (text hidden behind decorative shapes, a hard-coded date) and had them fixed, then added my own screens and features.

## Risks and Next Steps

| Risk | How ReLoop handles it |
|---|---|
| Hygiene trust | The canteen washes and seals every item; each QR code shows when it was last cleaned |
| Lost items | Late returns lose reward points |
| Rewarding plastic use | Reuse earns three times more than recycling |
| Fake photos | AI photo check and 3 snaps a day |
| Washing and start-up cost | Start with one canteen as a pilot |

**Next steps:** pilot at one canteen for a month, measure items borrowed and returned, then survey students and improve the app.

## Reflection
The LLM was most useful when it acted as a critical partner. It gave a clear picture of the problem and existing solutions, scored my idea honestly, and showed that my photo-points idea could work against the product's goal. Its output still needed checking: the generated mock-up had design errors, some estimates rested on assumptions, and its suggested names were generic. The final design came from weighing its feedback against my own ideas about what students would actually use.

## LLM Conversation Screenshots

**Figure 01: Understanding the problem**

![Figure 01 Understanding the problem](screenshots/Figure%2001%5BLLM%20-%20problem%20barriers%5D.png)

**Figure 02: Existing solutions**

![Figure 02 Existing solutions](screenshots/Figure%2002%5BLLM%20-%20existing%20solutions%5D.png)

**Figure 03: Brainstorming**

![Figure 03 Brainstorming](screenshots/Figure%2003a%5BLLM%20-%20ideas%5D.png)

![Figure 03 Brainstorming](screenshots/Figure%2003b%5BLLM%20-%20ideas%5D.png)

**Figure 04: Scoring**

![Figure 04 Scoring](screenshots/Figure%2004a%5BLLM%20-%20idea%20scoring%5D.png)

![Figure 04 Scoring](screenshots/Figure%2004b%5BLLM%20-%20idea%20scoring%5D.png)

**Figure 05: Name and features**

![Figure 05 Name and features](screenshots/Figure%2005%5BLLM%20-%20name%20and%20features%5D.png)

**Figure 06: Target user**

![Figure 06 Target user](screenshots/Figure%2006a%5BLLM%20-%20target%20user%5D.png)

![Figure 06 Target user](screenshots/Figure%2006b%5BLLM%20-%20target%20user%5D.png)

**Figure 07: Evaluating my ideas**

![Figure 07 Evaluating my ideas](screenshots/Figure%2007a%5BLLM%20-%20Additional%20ideas%5D.png)

![Figure 07 Evaluating my ideas](screenshots/Figure%2007b%5BLLM%20-%20Additional%20ideas%5D.png)

![Figure 07 Evaluating my ideas](screenshots/Figure%2007c%5BLLM%20-%20Additional%20ideas%5D.png)

**Figure 08: Critique**

![Figure 08 Critique](screenshots/Figure%2008a%5BLLM%20-%20critique%5D.png)

![Figure 08 Critique](screenshots/Figure%2008b%5BLLM%20-%20critique%5D.png)

**Figure 09: Screen design**

![Figure 09 Screen design](screenshots/Figure%2009a%5BLLM%20-%20screen%20design%5D.png)

![Figure 09 Screen design](screenshots/Figure%2009b%5BLLM%20-%20screen%20design%5D.png)

## How to View the Prototype
Open `group-activity/prototype-mockup.html` in any web browser. An internet connection is needed for the Poppins font.

## Folder Structure
```
Lab-02-LLM-Everyday-Life/
├── README.md
├── group-activity/
│   ├── activity-outcomes.md
│   ├── discussion-summary.md
│   └── prototype-mockup.html
├── Presentation/
│   └── ReLoop Lab 02 Presentation.pdf
├── Prototype/
│   ├── All screens.png
│   ├── Homepage.png
│   ├── Challengespage.png
│   ├── Snap and Earn page.png
│   └── Rewardspage.png
└── screenshots/
    └── Figure 01 to Figure 09 (LLM conversation)
```
