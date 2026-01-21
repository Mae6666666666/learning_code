# T Level Digital Software Development: Assignment Guide

## The Key Thing to Understand

**Your code can be perfect and you can still lose marks.**

T Level assessors are not just checking if your software works. They are checking if you can **think and explain like a junior developer in a real company**.

---

## The 5 Sections Every Assignment Needs

Even if the assignment does not clearly ask for these, **include them anyway**.

---

### Section 1: Problem Understanding

**What the assessor is really asking:** "Does this student actually understand what they are building and why?"

#### Questions to answer in your work:

- [ ] What is the actual problem I am solving?
- [ ] Who will use this? (Be specific - not just "users")
- [ ] What must it do? (List the requirements)
- [ ] What are the limits or constraints? (Time, technology, data, etc.)

#### Example paragraph:

> The client requires a booking system for a small hair salon. The primary users are reception staff who need to schedule appointments quickly between customer calls. The system must handle multiple stylists, prevent double-bookings, and work on the existing reception computer which runs Windows 10.

#### Ask yourself:

> "If I handed this to another student, would they understand exactly what needs to be built and why?"

---

### Section 2: Planning and Design

**What the assessor is really asking:** "Did this student think before they coded, or did they just start typing?"

#### Things to include (pick what fits your project):

- [ ] Flowchart showing how the program flows
- [ ] Pseudocode for tricky parts
- [ ] Wireframes or sketches of screens/interfaces
- [ ] Data model (what data is stored and how it connects)
- [ ] User journey (steps a user takes to complete a task)

#### Questions to answer in your work:

- [ ] What did I plan before I started coding?
- [ ] Why did I design it this way?
- [ ] What other designs did I consider?

#### Magic sentence to include:

> "This design was chosen because..."

#### Examples:

> "This design was chosen to keep the code simple and easy to update later."

> "A three-table database structure was chosen to avoid repeating data and make searches faster."

#### Ask yourself:

> "Could someone else build this from my plans without talking to me?"

---

### Section 3: Development Decisions

**What the assessor is really asking:** "Can this student explain WHY they made their choices, not just WHAT they built?"

**This is NOT about showing your code. It is about explaining your thinking.**

#### Questions to answer in your work:

- [ ] Why did I use this programming language?
- [ ] Why did I structure the code this way?
- [ ] Why did I use these particular tools/libraries/frameworks?
- [ ] What other approaches could I have taken?
- [ ] Why was my approach better for this situation?

#### How to turn your thoughts into marks:

| What you might say out loud | What to write instead |
|----------------------------|----------------------|
| "I used Python because I know it" | "Python was selected due to its readability and suitability for rapid development" |
| "I did it this way because it was easier" | "This approach was chosen to simplify implementation and reduce potential errors" |
| "I put everything in functions" | "A modular structure was used to improve code reusability and make testing easier" |
| "I used a list instead of a database" | "A list-based data structure was chosen as the data set is small and does not require persistent storage" |

#### Ask yourself:

> "If someone asked me 'why did you do it that way?' would my written work answer them?"

---

### Section 4: Testing and Validation

**What the assessor is really asking:** "Did this student properly check their work, or did they just run it once and hope for the best?"

**"It works" is not enough. You need to PROVE it works.**

#### What to include:

- [ ] A test table (see template below)
- [ ] Tests for normal inputs
- [ ] Tests for edge cases (empty inputs, very large numbers, etc.)
- [ ] Tests for invalid inputs (what happens if someone types letters where numbers should go?)
- [ ] Any bugs you found and how you fixed them

#### Test table template:

| Test | Input | Expected Result | Actual Result | Pass/Fail | Notes |
|------|-------|-----------------|---------------|-----------|-------|
| Valid booking | Name: "Smith", Date: 15/03/2025, Time: 10:00 | Booking confirmed message | Booking confirmed message | Pass | |
| Empty name | Name: "", Date: 15/03/2025, Time: 10:00 | Error message shown | Error message shown | Pass | |
| Past date | Name: "Smith", Date: 01/01/2020, Time: 10:00 | Error: cannot book past dates | Booking was accepted | Fail | Fixed by adding date validation |

#### Questions to answer in your work:

- [ ] What tests did I run?
- [ ] What did I expect to happen?
- [ ] What actually happened?
- [ ] Did I find any bugs? How did I fix them?

#### Ask yourself:

> "If this was going to be used by real people tomorrow, would I be confident it would not break?"

---

### Section 5: Evaluation and Reflection

**What the assessor is really asking:** "Can this student learn from their own work like a real developer would?"

**This section is where distinction grades are won or lost.**

#### Questions to answer in your work:

- [ ] What went well?
- [ ] What did not go well?
- [ ] What would I do differently next time?
- [ ] How does my solution meet the original requirements?
- [ ] What would I add if I had more time?

#### Sentence starters:

> "The solution successfully meets the requirement for... because..."

> "One challenge encountered was... which was resolved by..."

> "If this project were to be extended, I would add... because..."

> "In future projects, I would approach... differently by..."

#### Ask yourself:

> "What have I learned from this project that I would do differently next time?"

---

## Quick Checklist Before Submitting

Go through your work and check:

- [ ] Have I explained what the problem is and who it is for?
- [ ] Have I shown my planning (diagrams, pseudocode, sketches)?
- [ ] Have I explained WHY I made my choices, not just what I built?
- [ ] Have I included a proper test table with expected AND actual results?
- [ ] Have I reflected on what went well and what I would improve?

---

## The Translation Trick

If you find it hard to write things in "assessor language", try this:

1. **Say it out loud** - explain what you did as if talking to a friend
2. **Write down** what you said
3. **Rewrite it** to sound more professional

You are not changing your ideas. You are just changing how they sound.

| You said | Write this instead |
|----------|-------------------|
| "It was hard to do" | "This presented a challenge" |
| "I fixed the bug" | "The error was identified and resolved" |
| "I think it works well" | "The solution effectively meets the requirements" |
| "I would make it better" | "Future improvements could include" |
| "I picked this because it is simple" | "This approach was selected for its simplicity and maintainability" |

---

## Remember

Your assessor cannot read your mind. If you thought about something but did not write it down, **it does not exist** as far as your marks are concerned.

The work you hand in should answer the question: **"What was this student thinking and why?"**
