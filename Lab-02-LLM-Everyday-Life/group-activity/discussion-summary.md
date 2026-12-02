# Discussion Summary - How I Used the LLM

I used LLMs as my product-development partner in two parts:
1. **Developing the concept:** a structured conversation of nine prompts, from understanding the problem to designing the screens (screenshots in `../screenshots/`).
2. **Building the prototype and presentation:** an LLM generated the mock-up code and slides, which I reviewed, corrected and extended with my own ideas.

In both parts the LLM produced options and feedback; the decisions were mine.

---

## Part 1: Prompt-by-prompt evidence

### 1. Understanding the problem
**Screenshot:** `Figure 01[LLM - problem barriers].png`

**Prompt:** asked for the top 5 reasons students at a Sri Lankan university keep using single-use plastic even when they want to be eco-friendly.

**LLM answer (summary):** (1) no time between lectures; (2) vendors give plastic by default (lunch sheets, styrofoam boxes, siri-siri bags); (3) carrying and washing reusables is a hassle; (4) few places to refill or wash; (5) plastic feels free and reusables bring no reward. Its conclusion: *convenience, defaults and infrastructure matter more than attitude.*

**My decision:** I used this as the core problem statement. The product must make the green choice the fastest and most rewarding one, not just raise awareness.

### 2. Existing solutions
**Screenshot:** `Figure 02[LLM - existing solutions].png`

**Prompt:** asked which existing products or schemes try to solve this, and why each fails with students.

**LLM answer (summary):** personal reusable cups (forgotten at home), cup lending schemes (too few return points), deposit-return systems (deposit too small), bring-your-own discounts (discount too small), recycling apps and smart bins (tackle disposal, not reduction), and plastic bans and campaigns (no convenient alternative). The common gap: *they all put the effort on the student.*

**My decision:** a new product should remove effort instead of asking students to try harder. The point that lending schemes fail when returning is inconvenient led to having many drop-off points on everyday routes.

### 3. Brainstorming ideas
**Screenshots:** `Figure 03a[LLM - ideas].png`, `Figure 03b[LLM - ideas].png`

**Prompt:** asked for 8 product ideas, each with a name, a one-line description and the barrier it removes.

**LLM answer (summary):** SwapBox, FoldGo Kit, TapRefill, GreenPoints ID, Pre-Order & Bring, Plastic-Off Default, Locker Loop and Faculty Plastic Challenge. It named SwapBox, Pre-Order & Bring and GreenPoints ID as the strongest and suggested they could be combined.

**My decision:** shortlisted the shared-box idea (SwapBox) and the rewards idea (GreenPoints ID), and decided to combine borrowing with rewards.

### 4. Scoring the ideas
**Screenshots:** `Figure 04a[LLM - idea scoring].png`, `Figure 04b[LLM - idea scoring].png`

**Prompt:** asked for scores from 1 to 5 on convenience, cost, environmental impact and feasibility, including my own idea (a campus cup and food-box borrowing system with QR codes, drop-off points and an app).

**LLM answer (summary):** my idea scored **14/20** (convenience 4, cost 2, impact 5, feasibility 3). The LLM said it is essentially SwapBox with tracking added; QR tracking helps items come back, but needing an app adds a step and the cost is high. To improve it: let staff scan the container with the student ID so the app is optional, add GreenPoints rewards for on-time returns with a small late charge, and pilot it small. With these changes it estimated **15-16/20**.

**My decision:** accepted the advice: borrowing works by scanning at the counter, rewards were added, and the plan starts with a one-canteen pilot. I kept the app because the points, challenges and rewards live there.

### 5. Name and key features
**Screenshot:** `Figure 05[LLM - name and features].png`

**Prompt:** asked for 5 short names and 6 key features, including one that uses an LLM.

**LLM answer (summary):** names LoopBox, ReCampus, BoxBack, Punchi Loop and GreenGrab. Features: scan-to-borrow at the counter, drop-off points around campus, central washing and hygiene tracking, rewards and late-return nudges, an impact dashboard, and an LLM assistant ("Ask Loop") in English, Sinhala or Tamil.

**My decision:** I did not use the suggested names and kept my own name, **ReLoop** ("reuse" plus "loop"). I kept scan-to-borrow, drop-off points, rewards and the LLM assistant (which I call EcoAssist), and used the hygiene-tracking idea in the risks section.

### 6. Target user
**Screenshots:** `Figure 06a[LLM - target user].png`, `Figure 06b[LLM - target user].png`

**Prompt:** asked for a short persona for ReLoop's target user.

**LLM answer (summary):** **Nethmi Perera**, 21, a second-year IT undergraduate who commutes by bus. She buys food on campus 2-3 times a day, is always on her phone, and has a reusable bottle at home she rarely remembers. She wants to be eco-friendly and likes small rewards, but is frustrated by queues, heavy bags, nowhere to wash containers and plastic being given automatically.

**My decision:** used the persona to check each feature: everything must save Nethmi time or give her a reward.

### 7. Evaluating my own ideas
**Screenshots:** `Figure 07a[LLM - Additional ideas].png`, `Figure 07b[LLM - Additional ideas].png`, `Figure 07c[LLM - Additional ideas].png`

**Prompt:** I added three ideas of my own and asked the LLM to evaluate them: (1) a Challenges page with fun games and activities about stopping pollution; (2) points for photos of plastic thrown into a bin, and lost points for littering; (3) after 500 points, extra points spendable at popular food and clothing places such as Barista or Mimosa, with offers from them.

**LLM answer (summary):**
- **Challenges:** motivating because they make the topic social, but interest fades and games can become a distraction. Tie challenges to real actions.
- **Photo points:** this *rewards using plastic* (students could buy extra bottles for points), cheating is easy, a littering penalty needs surveillance and is hard to enforce, and losing points makes students quit. Give the most points for avoiding plastic, a few for recycling, drop the penalty, and limit uploads with AI checks.
- **500-point rewards:** brands feel valuable, but partners need a business reason (present them as *target* partners), 500 points is a long wait (about 7 weeks at 10 points a day), points can lose value, and fast-fashion rewards could send a mixed message. Add small early rewards, such as a canteen tea at 100 points.

**My decision:** I agreed that my photo idea undermined the product's goal and changed it, while keeping the parts I believed in:
- reuse photos earn **+15** and recycling photos **+5**, so nobody gains by buying plastic;
- **dropped the −20 littering penalty**;
- added a **limit of 3 snaps a day** and an AI photo check;
- added an **early reward at 100 points** (free canteen tea) and kept partner offers after 500;
- labelled Barista and Mimosa as **target partners, not confirmed**;
- kept the games, and made the daily challenge a real action ("skip single-use plastic before 12:00").

### 8. Critique
**Screenshots:** `Figure 08a[LLM - critique].png`, `Figure 08b[LLM - critique].png`

**Prompt:** asked the LLM to critique the full concept as a sceptical student and as the canteen manager.

**LLM answer (summary):** the student worries about whether boxes are clean, whether borrowing is slower than a parcel, late charges, drop-off locations, points taking too long, and "another app". The canteen manager worries about washing labour and cost, the upfront cost of containers, lost or broken boxes, slower service at peak times, running out of clean boxes, food-safety responsibility, and what the canteen gains. Biggest risks: **hygiene trust** for students and **washing logistics and cost** for the canteen.

**My decision:** built the risks table around these points (washing and sealing, a "last cleaned" record, late returns losing points, a one-canteen pilot), and the 100-point reward answers the "points take forever" concern.

### 9. Screen design
**Screenshots:** `Figure 09a[LLM - screen design].png`, `Figure 09b[LLM - screen design].png`

**Prompt:** asked what the Home, Challenges, Snap & Earn and Rewards screens should show and why.

**LLM answer (summary):** Home: points balance with a progress bar, borrowed items with return deadlines, nearest drop-off, weekly impact and a chat button. Challenges: real-action challenges, a faculty leaderboard, mini-games and badges. Snap & Earn: high points for reusables in use, low points for recycling, an AI check, a daily limit and no penalties. Rewards: balance, reward tiers (early canteen rewards, brand offers at 500+), a redeem QR code, points history and expiring offers.

**My decision:** built the four screens using its structure: points and progress, borrowed items, a daily challenge with games, the AI check and daily limit, and tiered rewards. To keep the prototype simple I left out the leaderboard, badges, points history and redeem QR code, which would come in a later version.

---

## Part 2: Building the prototype and presentation

| # | What I asked | What the LLM produced | My decision or change |
|---|---|---|---|
| 1 | To restyle the app like a reference design I chose (lavender background; orange, blue and pink rounded cards; light and dark screens) | A mock-up in that style | Chose the visual direction myself, using my design background |
| 2 | To make a 2-3 minute presentation in the style of a template I picked | An 8-slide deck with speaker notes | Chose the template and reviewed the slides and script |
| 3 | Reviewed the mock-up | | **Found two errors in the LLM's output:** text was hidden behind the flower and cup shapes, and the date was hard-coded. Asked for the text in front and today's date filled in automatically |
| 4 | Asked for four screens with my ideas | Home, Challenges, Snap & Earn and Rewards screens | Reviewed the screens |
| 5 | Applied the decisions from prompt 7 | Updated screens: reuse +15, recycling +5, 3 snaps a day, no penalty, early reward at 100 points, target-partner note | Checked that the prototype, slides and documents all describe the same design |

---

## What the LLM did well
- Gave a clear, local view of the problem (siri-siri bags, lunch sheets, rice-and-curry parcels) and of why existing schemes fail.
- Scored the ideas honestly, including my own, and explained how to improve it.
- **Challenged my ideas** instead of just agreeing: it showed that my photo-points idea could reward using more plastic.
- Turned the concept into a working, styled prototype and a presentation quickly.

## What the LLM did badly
- Its generated mock-up had **design errors** (text covered by decorations, a fixed date) that I had to spot.
- It made **assumptions without data**, for example "about 10 points a day" when estimating the 7-week wait, and that campuses lack sinks.
- Its suggested names were generic, so I kept my own.
- It cannot check whether real brands would agree to be partners.

## What I learned
An LLM is most useful as a critical partner, not just an idea generator. The most valuable moment was when it criticised my own idea and I had to decide what to change and what to keep. Its output still needed checking, and the final design choices needed human judgement about what students would actually use.

## Presentation Plan (2-3 minutes, 8 slides)
| Time | Slide | Content |
|---|---|---|
| 0:00-0:10 | 1. Cover | Introduce myself and ReLoop |
| 0:10-0:35 | 2. The problem | Convenience beats good intentions: three barriers |
| 0:35-1:00 | 3. The product | ReLoop concept and the target user |
| 1:00-1:30 | 4. Key features | Borrow, return, Snap & Earn, challenges, tiered rewards, EcoAssist |
| 1:30-1:55 | 5. Prototype | The four app screens |
| 1:55-2:30 | 6. How I used the LLM | The process and the decisions I made after its critique |
| 2:30-2:50 | 7. Risks and next steps | Hygiene, lost items, rewarding plastic, fake photos, cost; pilot plan |
| 2:50-3:00 | 8. Thank you | Questions |