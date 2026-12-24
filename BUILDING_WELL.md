# What New Builders Need to Build Well
## Knowledge, habits, and cheap failures for young and non-professional builders in the age of AI

- Author: H. Ukawa (UAG Project)
- Status: Position paper, v0.1, published for discussion (December 3, 2026)
- This English text is the authoritative version. A Japanese translation is available as `BUILDING_WELL.ja.md`. Japanese version: [https://awaku7.github.io/democratized-software-production/building-well/ja/](https://awaku7.github.io/democratized-software-production/building-well/ja/)
- Companion essay: "Software Production When Everyone Can Build" (the first essay) [https://awaku7.github.io/democratized-software-production/paper/](https://awaku7.github.io/democratized-software-production/paper/) — the first essay treats the side of systems and organizations; this one treats the side of the people who build.
- A third essay, "Choosing and Trusting Software When Everyone Can Build," treats the side of users and society: [https://awaku7.github.io/democratized-software-production/choosing-and-trusting/](https://awaku7.github.io/democratized-software-production/choosing-and-trusting/)
- A fourth essay, "A Work Is Not a Service," treats the act of publishing and its responsibility: [https://awaku7.github.io/democratized-software-production/work-or-service/](https://awaku7.github.io/democratized-software-production/work-or-service/)

## Abstract

With AI, young people and people whose main work is not software development can now build software. But being able to build, and being able to build well, are different things. This essay organizes what building well requires into three parts: knowledge, habits, and experience. The knowledge needed first is not depth but the range in which a builder can tell what is dangerous. The habits are procedures — build small and check small, keep records, pass work in front of other eyes — and can be learned as ways of using tools. The experience is a count of failures survived and repaired, and it has no shortcut. Independent developers who belong to no organization face different constraints from those inside one, and need support of a different shape; the essay treats that too. On that basis, the essay proposes using AI not only as something that builds for you, but as a teacher and as a reviewer. Work you cannot explain yourself is not yet yours.

## 1. Introduction

The first essay argued that only the cost of building has fallen, while the costs of verifying, protecting, and continuing have not, and that this asymmetry produces silos, reinvention, and operational debt. That was the side of systems and organizations.

This essay is about the other side: the people who build. There are more of them now — young people, people whose main work lies elsewhere, people who have only just begun to learn, and people who build alone, belonging to no organization. Starting to build has become very easy, thanks to AI. What, then, does such a person need in order to build well?

The short answer is: not more programming-language knowledge. Most of building well lies outside writing code. What is needed is a minimum understanding of how systems work, the habit of verifying, and experience of failure. The rest of this essay takes these in order.

## 2. What "building well" means

Building well does not mean using impressive technology. It means a state like the following.

- The work does not merely run; its author can explain why it runs that way.
- Its ways of breaking are known, including under strange input and mid-way failure.
- There are mechanisms that catch mistakes: tests, records, other people's eyes.
- It can be repaired later. Someone other than the author can trace the reasons.
- It does not carelessly endanger its users' data or safety.

Put the other way: something that runs, but that nobody can explain, that cannot be repaired when it breaks, and whose reasons were never recorded, is not built well. The first essay described "artifacts that remain but cannot be fixed" as seen from the organization's side; from the builder's side, the same problem is "work that is not built well reaching production."

In 1985, Naur argued that the real product of programming is not the program text but the understanding — the theory — formed in the programmer's mind. The code records only part of it. Code left behind without that understanding can be neither repaired nor extended. This matters most in an age when AI writes the code: holding the code is not enough. Without the understanding, the work is not yet yours.

## 3. The knowledge needed

Knowledge does not all need to be deep. Order matters, and what is needed first is not the fine detail of a language but the range in which a builder can tell what is dangerous.

- **Data and state** — Where the data lives, who changes it, and when. A feel for how more state means more ways to break.
- **Failure as the default** — Strange input arrives. Connections drop. Processing stops halfway. Saving fails. Work designed only for the normal case breaks somewhere, without exception.
- **Authority and secrets** — Who may be shown what. Not putting keys or personal information where they must not be.
- **The basic tools** — Keeping history in Git. Reading error messages. When something does not work, separating what was changed from what was not.

Above all, a builder needs to know what they do not know. Advancing without knowing that you do not know is the most dangerous state of all. Being able to say "I don't know" is not a weakness; it is the entrance to building well.

## 4. The habits needed

After knowledge come habits. Habits are procedures, not talent, so they can be taught, and they can be built into tools.

- **Build small, check small** — Never make a large change at once. Mark off what has been verified as you go.
- **Keep records** — Leave history in Git, and write briefly why a choice was made. Think of it as a letter to your future self and to others.
- **Write tests** — Leave what you verified in a form that can be verified again. A test is not only for quality; it is where you write down what you believe correct behavior is.
- **Pass work in front of other eyes** — Accept review. The assumptions you cannot see in your own work are found by other people's eyes, or not at all.
- **Look for what already exists** — Before building, look for parts and precedents. The first essay's principle "search before you build" is the same as a personal habit.
- **Isolate the fault** — When something does not work, do not change things blindly. Separate where it is normal from where it becomes abnormal, then repair.

None of this changes when AI does the building. If anything, because the volume generated is larger, the habits of verifying matter more than the speed of writing.

## 5. The experience needed

Beyond knowledge and habits lies experience, and the center of experience is a count of failures.

Break something, repair it, understand why it broke: one pass through that cycle creates one piece of judgment. What happens at the edges, and where safety gives way, is learned faster and more surely from one painful episode than from study. What young and non-professional builders usually lack is not talent; it is a count of failures that were cheap.

So what is needed is a place where failure is cheap. Breaking things in a prototype costs little. Separating prototypes from production was, in the first essay, a matter of organizational stages; from the learner's side, it is also a mechanism that makes the tuition of failure cheap.

Reading other people's code is experience too. Good code teaches patterns; bad code and its incidents teach ways of breaking. Looking only at what you built yourself does not widen the range of breakage you have seen.

Experience has no shortcut. But recording failures, reflecting on them, and learning from other people's failures as well can increase what one failure teaches.

## 6. Independent developers outside organizations

This essay also wants to cast light on people who build alone, outside any organization. An independent developer is not an immature version of an organizational one; the constraints are simply different.

There are strengths. The understanding of the whole sits in one head: the "theory" of Section 2, in Naur's sense, is held without a break. Decisions are fast, and the freedom to build is large.

The difficulties, on the other hand, are clear.

- **No eyes and ears** — There is no one to review, and no one to ask when stuck. Of the habits in Section 4, passing work in front of other eyes is the hardest to do alone.
- **Everything rests on one person** — Building, verifying, protecting, and continuing are all one person's work. Rest stops everything, and if the person can no longer continue, there is no one to hand over to.
- **No way to be found** — Without an organization's backing, there are few ways for the work to become known. The first essay's "register what you build" is needed most by individuals: registries and places to publish are what connect an individual's existence to society.
- **Limited time and money** — The work is done alongside a main occupation and a life. An unsustainable pace does not continue.

So what independent developers need differs somewhat from what organizational builders need.

- **Loose horizontal ties** — Not membership, but relationships that lend eyes and ears: communities, study groups, exchanges in public places. These stand in for reviewers and people to ask.
- **Support from the tooling side** — One person cannot staff the role of checker. Safe defaults and automated checks carry that role.
- **A habit of publishing small and receiving reactions** — Users' voices become part of review. Releasing early is also how work gets found.
- **A way to stop, and a way to leave things behind** — Against the day the work can no longer continue, leave the code and the reasons in a form someone can take over. An individual's work becomes an "artifact that cannot be fixed" the moment its author walks away. How it is left behind is part of building it well.

Ties, however, do not come from belonging alone. Making an account and watching is not borrowing eyes. What creates ties is putting the process outside: not only finished work, but the judgments and failures along the way; looking at others' work and responding to it; asking small favors and being asked. Only with that reciprocity do ties begin to work. Choose a place not by how many people are in it, but by whether responses come back.

Mechanisms that let individuals publish without being closed in are also appearing. An example is Standard.site: on AT Protocol (the foundation under Bluesky), it gives long-form publications a shared shape for their metadata only, leaving content formats to each platform. Its aims are to make discovery and indexing easier, and to let content and audience move together when a writer changes hosts. No single platform controls the standard; it spreads by adoption. It is a piece of social infrastructure for publishing tied to one's own domain rather than locked into a platform — the same idea as the first essay's "standardize only the boundaries."

There is also the barrier of language. When the place widens beyond one's own country, English stands in the way, and it cannot be wholly avoided. But its height depends on the use. For reading, and for being found, it has become much lower, thanks to translation and to mechanisms, like schemas, that do not depend on language. For discussion and consultation — the reciprocating part — a barrier remains in the fine turns of phrase. The practical shape is two layers: build the reciprocity in places that use your own language, and put out what you publish — the work itself and a short summary — in a form that also reaches in English. In the developer world, short and precise English, and code and working artifacts as a common language, make the difference smaller.

## 7. How to use AI

Using AI only as something that builds for you wastes it. For building well, there are other uses.

- **As a teacher** — Ask about unfamiliar words and mechanisms on the spot. But do not take the answers on trust; run things and check.
- **As a reviewer** — Have another pair of eyes look at work you (or an AI) wrote. Ask for weak settings, over-broad authority, and missed edge cases.
- **As a testing partner** — Have the specification stated in words and tests generated, and verify the specification side yourself.
- **As an explanation partner** — Explain the finished work in your own words, and ask again about the places where you stall. The parts you cannot explain are the parts you do not understand.

The line to draw is one: the final judgment is yours. Increasing volume without the eyes to verify AI output means producing, with your own hands, exactly the harms the first essay described — work that cannot be fixed, work that is not protected, work with no owner.

## 8. What those who support builders can do

Teachers, organizations, and those who arrived earlier can also help. For those who belong to no organization, communities, tooling, and places to publish carry part of this role.

- **Provide patterns and automated checks** — Mechanisms that point out mistakes early, cheaply, and without anger. For a learner, a machine's check is often kinder than a person's attention.
- **Provide someone to ask** — Whether there is a person to ask when stuck decides whether a failure becomes learning or abandonment.
- **Show good examples** — Real, well-built work close at hand. Examples teach more than explanations.
- **Provide stages** — Prototypes free, production conditional. Not handing over production responsibility all at once, and not blaming failure too hard, are both needed for people to continue.

## 9. Limits

This organization has limits. Experience cannot be taught. Knowledge and habits can be handed over, but judgment is built only by accumulating one's own failures. Entry points also differ by person: the young have time but no experience; people with another main occupation have experience but no time. The right mixture of what is needed differs per person, and this essay has described only the common ground.

## 10. Conclusion

What young and non-professional builders need, in order to build well, is not additional code-writing power. It is three things: a minimum understanding of how systems work, the habit of verifying, and experience of failure accumulated cheaply. Independent developers need, in addition, horizontal ties that lend them eyes and ears, and a way of leaving their work behind for the day they can no longer continue it.

AI can help with all of them — not only by building, but by teaching, reviewing, and verifying. On one condition: work you cannot explain yourself is not yet yours. Building includes everything up to the point where you can explain it.

## References

- Naur, P. "Programming as Theory Building". Microprocessing and Microprogramming, 15, pp. 253-261, 1985. doi:[10.1016/0165-6074(85)90032-8](https://doi.org/10.1016/0165-6074(85)90032-8). (The argument that the product of programming is not code but the understanding in its author's mind; the basis of Section 2.)
- Brooks, F. P. The Mythical Man-Month: Essays on Software Engineering. Addison-Wesley, 1975. ISBN [0-201-00650-2](https://openlibrary.org/isbn/0201006502). (The classic showing that the difficulty of software development lies mostly outside the writing of it.)
- Standard.site. "One schema. Every platform." [https://standard.site/](https://standard.site/) (Shared lexicons for long-form publishing on AT Protocol; the example in Section 6.)
- Parnas, D. L. "On the Criteria To Be Used in Decomposing Systems into Modules". Communications of the ACM, 15(12), pp. 1053-1058, 1972. doi:[10.1145/361598.361623](https://doi.org/10.1145/361598.361623). (The classic on decomposition criteria and what should be hidden; a basis for this essay's thinking about boundaries.)
