# Activity Outcomes - ReLoop

## Product Name
**ReLoop** - "Use it, return it, loop it."

## Problem
Students want to avoid single-use plastic, but disposable cups, bottles and containers are quicker than carrying, washing and remembering reusables. Vendors hand out plastic by default, there are few places to refill or wash, and there is no reward for making the better choice. Convenience, defaults and infrastructure matter more than attitude.

## Target User
University students (about 18-25) who buy drinks and meals on campus every day, are price-sensitive, use their phones constantly, and care about the environment but will not go out of their way.

**Persona:** Nethmi Perera, 21, a second-year IT undergraduate who commutes by bus. She buys food on campus 2-3 times a day, has a reusable bottle at home that she rarely remembers, and feels guilty about plastic but has short breaks and nowhere to wash a lunch box. *"I want to stop using so much plastic, but I barely have time to eat, let alone wash a lunch box."*

## Product Concept
A campus app built around a shared pool of reusable cups and food boxes, with an **Eco Points** reward system. Students scan a QR code to borrow an item, return it at any drop point, and earn points for reusing and for taking part in challenges. A small reward at 100 points gives a quick win, and once students pass 500 points, every extra point can be spent on offers at popular food, coffee and clothing places.

## Key Features
1. **Scan and borrow:** borrow a reusable cup or food box with one QR scan at the counter, with no deposit hassle.
2. **Return anywhere:** return items at drop points on everyday routes (lecture halls, library, bus stops). The canteen washes, seals and reuses them.
3. **Snap & Earn:** post a photo as proof of a green action, checked by AI. **Reuse earns the most:** your own cup, bottle or box in use earns +15; plastic correctly sorted into a recycling bin earns +5. Up to **3 snaps a day**. There is no penalty.
4. **Challenges and games:** a daily challenge tied to a real action (for example "skip single-use plastic before 12:00") plus games and activities about stopping pollution: a bin-sorting game, a plastic quiz and campus clean-up events.
5. **Tiered rewards:** a free canteen tea at **100 points** as an early reward. After **500 points**, every extra point becomes spendable at partner places, and students receive offers from them (target partners such as Barista for coffee or Mimosa for clothing).
6. **EcoAssist (LLM):** a chat assistant that suggests plastic-free swaps, explains what can be recycled, and sends reminders such as "borrow a cup, you have a 6-hour lab today".

## How the Points Work

| Action | Points |
|---|---|
| Borrowing and returning a ReLoop item | Points for on-time returns; late returns lose points |
| Photo of your own cup, bottle or box in use | +15 |
| Photo of plastic sorted into a recycling bin | +5 |
| Photo limit | 3 snaps a day |
| Daily challenge | +30 |
| Sorting game / plastic quiz / clean-up event | +20 / +15 / +50 |
| 100 points | Early reward: free canteen tea |
| 500 points | Partner offers unlocked; every further point is spendable |

### Changes made after the LLM's critique
My first version gave +10 for any plastic item photographed in a bin, deducted 20 points for littering, and only rewarded students at 500 points. The LLM pointed out that this would reward buying *more* plastic, that a littering penalty needs surveillance and is hard to enforce, that losing points makes people quit, and that 500 points is a long wait. I kept the photo points and partner rewards, but changed them so that reuse earns three times more than recycling, removed the penalty, added a daily limit, and added an early reward at 100 points.

## Why Students Would Use It
It is easier than carrying a bottle (borrow anywhere), it is fun (games and challenges), it gives quick wins (100-point reward), and it pays off (offers at places students already like).

## Visual Prototype
`prototype-mockup.html` shows four app screens: **Home** (Eco Points, today's date filled in automatically, streak and borrowed items), **Challenges** (daily challenge, games and activities), **Snap & Earn** (AI photo check, points rules and the daily limit) and **Rewards** (the early reward, the 500-point goal and partner offers). Screenshots are in `../Prototype/`.

## Risks and Next Steps
- **Hygiene:** students may not trust shared boxes. The canteen washes and seals every item, and each QR code shows when it was last cleaned.
- **Lost items:** late returns lose reward points.
- **Rewarding plastic use:** reuse earns three times more than recycling.
- **Fake or repeated photos:** AI photo check and 3 snaps a day.
- **Washing cost and start-up cost:** pilot with one canteen first.
- Partner brands are **target** partners, not confirmed, and points and figures in the prototype are illustrative. Real partnerships and impact numbers would need to be agreed and measured.