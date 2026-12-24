# Software Production When Everyone Can Build
## Silo Formation, Wheel Reinvention, and Operational Debt in the Age of AI-Assisted Development

- Author: H. Ukawa (UAG Project)
- Status: Position paper v0.1, published for discussion (2026-12-03)
- This is the English text. A Japanese version is available as `PAPER.ja.md`; in case of divergence, this English text prevails. Japanese version: [https://awaku7.github.io/democratized-software-production/paper/ja/](https://awaku7.github.io/democratized-software-production/paper/ja/)
- Companion essay: "What New Builders Need to Build Well" (the second essay) [https://awaku7.github.io/democratized-software-production/building-well/](https://awaku7.github.io/democratized-software-production/building-well/) — this paper treats the side of systems and organizations; the companion treats the side of the people who build.
- A third essay, "Choosing and Trusting Software When Everyone Can Build," treats the side of users and society: [https://awaku7.github.io/democratized-software-production/choosing-and-trusting/](https://awaku7.github.io/democratized-software-production/choosing-and-trusting/)
- A fourth essay, "A Work Is Not a Service," treats the act of publishing and its responsibility: [https://awaku7.github.io/democratized-software-production/work-or-service/](https://awaku7.github.io/democratized-software-production/work-or-service/)

## Abstract

AI has made it possible for people who previously could not build software to build it. That change is welcome. This paper addresses the structural harms that advance behind it. Only the cost of building has fallen; the costs of verifying, protecting, and continuing have not. As a result of this asymmetry, three classes of harm accumulate: (1) silo formation, in which systems are built independently of one another; (2) reinvention of existing wheels; and (3) operational debt, including artifacts that even their creators cannot repair, a growing burden on those who review, and blurred ownership. This paper explains the mechanisms that produce these harms and proposes principles for addressing them without giving up the freedom to build. The principles are three: search before you build; register what you build; name an owner before you widen its use. The concrete measures are to make reuse cheaper than reinvention, to separate the requirements for prototypes from those for production, to require placement in a managed repository at the stage where use widens, and to automate checking and registration on the side of the tooling rather than relying on human diligence.

## 1. Introduction

The use of AI is, in itself, entirely welcome. People who could not build are now building. Inside organizations, people whose main job is not development now create tools fitted to their own work. Outside organizations, individuals publish small services and applications one after another. The widening of who can build is, without question, a good thing.

But the widening has a reverse side. The claim of this paper is simple: the cause of the harms is not that more people can build, but that only the cost of building has fallen. The cost of software production does not consist of building alone. One must also search for what already exists, verify what was made, keep it safe, keep it running, keep repairing it, and retire it cleanly when it is no longer needed. AI has not lowered these costs to the same degree. Some of them have grown, in proportion to the volume now being produced.

This cost asymmetry connects behavior that is rational for an individual to outcomes that are irrational for the whole. For the task in front of a person, building something new for oneself is the fastest path. If everyone does so, however, an organization, and society at large, ends up with many similar systems standing apart from one another, no one able to see the whole, and maintenance costs that only accumulate. This paper organizes that structure into silo formation, wheel reinvention, and further harms (Section 3), and proposes principles in response (Section 5).

This is a position paper based on observation in development and operations practice, not an empirical study. Section 6 discusses how its claims could be tested.

## 2. What Changed: An Asymmetry of Costs

We divide the cost of software production into six parts.

1. **Searching** — finding out whether an existing component, library, internal tool, or prior work exists, and judging whether it fits one's purpose.
2. **Building** — designing, implementing, and reaching a working state.
3. **Verifying** — testing, review, and checking against intent, so that the result can be trusted to be correct.
4. **Protecting** — keeping the system safe: permissions, secrets, personal data, and weaknesses in the components it depends on.
5. **Continuing** — repairing the system as requirements and surroundings change, answering inquiries, and operating it.
6. **Retiring** — ending the system safely, including notice to its users, when it is no longer needed.

What AI has greatly lowered is, in the main, cost 2: building. Cost 1 does not fall for a person who does not know the words to search with. Costs 3 through 6 tend to rise in proportion to how much is produced. This asymmetry is the problem setting of this paper.

There is a second change: the relative prices of building and searching have inverted. Building used to be expensive, so searching was the cheaper option. Now there are many situations in which asking AI to produce something new feels cheaper than finding, understanding, and adapting something that already exists. This inversion is the direct trigger of the harms in Section 3.

## 3. The Harms

### 3.1 Silo Formation

Silo formation usually brings to mind existing departments and systems divided vertically. What is happening here runs in the opposite direction: silos grow from below. As more people can build, each builds, in their own place, the thing best fitted to their own purpose. Where data lives, what words mean, how permissions are handled, and how the system is operated come to differ slightly from one building unit to the next.

Each artifact is often well made for its own place. The problem appears when they must later be connected. The cost of aligning meanings, data, and permission models was not paid at build time; it is deferred, and it can only be paid through discussion among the people who built the pieces. Building has become faster, but coordination between people has not. That difference is what drives silo formation.

### 3.2 Reinvention of the Wheel

Existing wheels are reinvented for structural reasons, not only because builders lack knowledge. There are three.

First, one cannot search for what one does not know exists. Many who reinvent do not know the name of the existing thing, nor the words that describe it. This is why the cost of searching has not fallen.

Second, using the existing thing remains expensive: applications for use, permission adjustments, adaptation to small differences from one's purpose. Against these costs, building anew looks cheap.

Third, AI itself prefers generation to reuse. Asked for help, today's AI tends to answer with newly written code rather than by pointing to an existing component. The nature of the tool pushes reinvention forward.

Reinvention is not always wrong. Learning, fitting a narrow purpose, and the case where the existing wheel is genuinely poor are legitimate reasons. The problem is reinvention that happens as a default, without examination of the reasons, and whose result then remains in production use. A wheel may look round and turn, yet differ where load is applied, at edge conditions, and in safety. The judgment to see that difference does not grow from building experience alone.

### 3.3 Artifacts No One Can Repair

Among AI-built artifacts are some whose contents even their creators cannot explain. When the creator moves or leaves, the artifact loses the person who could repair it. While it runs, the problem is invisible; only when it breaks does it become apparent that no one can fix it. The person who paid the cost of building has not necessarily prepared a way to pay the cost of continuing. Every new artifact is one more candidate for this kind of abandonment.

### 3.4 Unpaid Protection Costs

Artifacts built with working as the first priority easily carry problems such as excessive permissions, secrets or personal data entered into AI services, and publication with weak settings. Outside organizations, crude copies and imitations of reputable products also multiply. Protection costs have a particular character: not paying them causes no immediate trouble. They are billed all at once, when an incident occurs.

### 3.5 The Burden on Those Who Read and Verify

Even as the volume of building grows, the volume of reading and verifying does not shrink. Review, inquiries, and incident triage concentrate on the small number of people who can do them. Long explanations, long documents, and long changes written by AI also consume the time of those who receive them. Because writing has become cheaper faster than reading has, an organization's attention runs short first. This harm is easily overlooked, and it grows heavier the longer the widening of production continues.

### 3.6 The Illusion of Competence, and Blurred Responsibility

Being able to produce something that works is different from being able to design, to respond to failures, and to take responsibility for the outcome. As the number of artifacts that work under normal conditions grows, that difference becomes harder to see. When a defect or a rights problem arises, there may be no one who can explain who decided on that design, and why, for an artifact that "AI made." Missed checks of licenses and copyright have the same structure. Responsibility does not arise naturally afterwards; it must be assigned at the time of building, or it belongs to no one.

### 3.7 Proliferation of Small Operations, and Loss of Trust

Accounts, fees, responses to updates, points of contact for inquiries: each is small, but as the number of artifacts grows, the total cost of supporting them swells. In addition, as artifacts that look polished but are crude inside become common, users no longer know which ones to trust. Loss of trust does not stop at the quality of individual artifacts; it makes people hesitate to use the field as a whole.

## 4. Why This Happens

It is a mistake to locate the cause of these harms in the attitude of the builders. In most cases, builders behave rationally toward the task in front of them. The cause is structural.

- **Individual rationality, collective irrationality.** The judgment that building for oneself is fastest is correct for the individual. Summed over everyone, the judgments leave duplication and dispersion behind.
- **Only coordination costs do not fall.** Aligning meanings, dividing responsibility, and deciding priorities can only be done through discussion among people, and AI does not make discussion faster.
- **The tools prefer generation.** Asked, AI writes something new. Pointing to and recommending what already exists does not happen unless it is built into the tooling as a behavior.
- **Evaluation leans toward production volume.** The number of things built and the speed of building are easy to measure. Having reused something, having merged a duplicate, having decided not to build, are hard to measure. What is measured decides behavior.

Responses must therefore act on costs and mechanisms, not on exhorting individuals to be careful.

## 5. Responses

### 5.1 Principles

The goal of a response is neither to reduce the number of people who build, nor to make them ask permission before building. The goal is to **make reuse cheaper than reinvention**. Alongside this, requirements are separated by stage: the entrance stays wide, and conditions rise as use widens. Rules are few and clear. The whole is summarized in three principles:

1. **Search before you build.**
2. **Register what you build.**
3. **Name an owner before you widen its use.**

### 5.2 Make Searching Come First

Make existing components, internal tools, and prior work findable before building begins. AI can be used here as well: from a statement of what one wants to do, candidates should appear even when the searcher does not know their names. Build into the tooling, as a default behavior, a step in which the AI searches for what exists before it generates. Lowering the cost of searching is the most direct response to reinvention.

### 5.3 Provide Common Patterns

The parts that every artifact needs, and that are expensive to get wrong — authentication, permissions, logging, notification — should be provided as settled patterns and components. An artifact that follows a pattern receives simplified checking and faster approval to widen its use. What matters is creating the state in which following the pattern is easier and faster than building freely, not multiplying rules that force compliance.

### 5.4 Separate the Stages

Do not impose the same conditions on every artifact. An example of stages:

- **Prototype** — used by the builder and a few people nearby. Almost no conditions, except a decided place and a deadline; at the deadline, the artifact is deleted or advanced to the next stage.
- **Shared** — used beyond the builder, for example across a department. Registration and a named owner are required, the artifact is placed in a managed repository, and the kinds of data it handles are made explicit.
- **Production** — used in ways that affect business operations or customers. The costs of verifying and protecting must demonstrably have been paid; checking, logging, incident response, and a retirement procedure are required.

Separating stages keeps the entrance wide while treating only artifacts with large impact heavily.

### 5.5 Registration, Automatically

What exists, under whose responsibility, for what purpose, using what data, depending on what: if this registry is not visible, neither duplication nor abandonment can even be noticed. Registration left to manual effort will always leak, so it must happen automatically, on the side of the building tooling and the places artifacts are kept. The registry is not only for management; it is also the foundation for the findability of Section 5.2. That the world of interacting agents has begun to value mechanisms of discovery and registration — an Agent Card in A2A, common ways of connecting such as MCP — is an expression of the same concern.

The most concrete foundation for registration is a repository under organizational management, such as GitHub or GitLab. Code that exists only on a personal computer, in a personal account, or inside a conversation with an AI is, from the organization's point of view, the same as not existing: no history remains, and no owner is recorded. At the stages where use widens — shared and production — placement in a managed repository may properly be made mandatory, because history, ownership, review, automated checking, and the registry itself all ride on it.

What should be mandatory, however, is not the name of a particular tool. Code placed in a personal GitHub account remains a silo. The properties to require are that the place is under management, that artifacts there can be found, and that history and ownership remain; GitHub or GitLab both serve, so long as they are the managed ones. Nor is the scope limited to code. Prompts, configuration, agent definitions, and no-code configurations must be included in the same places and the same registry, or they simply become the loophole. Conversely, if placement is mandatory uniformly from the prototype stage, builders who cannot bear the weight will move to invisible places. The staging of Section 5.4 — mandatory at the point of widening — is needed here as well.

### 5.6 Standardize the Boundaries, Not the Insides

Leave implementations free, and make only the connections common: the shapes of data at external boundaries (schemas), the handling of permissions, and how records are kept. Conformance is checked by automated tests, not by human eyes. When the boundaries are aligned, insides can later be replaced, and duplicates merged. The response to silo formation is not to gather everything into one, but to keep everything in a shape that can be connected.

### 5.7 Machines Check; People Judge

Checks for leaked secrets, weak settings, licenses, and outdated dependencies are performed automatically by machines, and stop the line when they hit. Human review is narrowed to the soundness of the design and the acceptance of responsibility. Given the growing volume of building, the premise that human eyes will look at everything cannot hold. Directing human attention to the judgments machines cannot make is the response to the burden of Section 3.5.

### 5.8 Evaluation and Periodic Review

Make reuse, merging of duplicates, and deletion of the unneeded objects of evaluation, not only the number of things built. Periodically, using the registry, take stock: artifacts that are unused, ownerless, or duplicated are surfaced as candidates for merging or retirement. Unless effort and recognition are provided for deleting, as they are for building, the swelling does not stop.

### 5.9 Outside a Single Organization

Unlike the inside of one organization, rules cannot be enforced outside. What works there are the mechanisms of standards, of accumulated and reputable public components, and of labeling by which users can tell things apart: market and practice, rather than regulation. Of this paper's principles, aligning boundaries and registering for visibility carry over to the outside in the form of standardization. Conversely, there is no fast remedy for reinvention and crude proliferation outside; one must rely on the slow remedies of standards and accumulated reputation.

## 6. Limitations and Future Verification

This paper is a position paper based on observation; it does not measure the size of the harms it describes. Testing its claims would require measurements such as:

- The rate of duplication among artifacts inside an organization, and how the cost of maintaining them changes over time.
- The proportion of artifacts that advance from prototype to production, and the proportion that are abandoned.
- How the ratio of time spent reviewing and answering inquiries to time spent building changes.
- How the reuse rate changes before and after a "search before you build" mechanism is introduced.

The responses also have side effects. If registration and stage conditions are too heavy, builders will build in places that are not visible, and the situation becomes worse, not better. Conditions must be kept to the minimum proportionate to impact. The principles of this paper are proposed as a starting point for holding that balance.

## 7. Conclusion

That more people can build is a good thing. The problem is that only the cost of building has fallen, while the costs of searching, verifying, protecting, continuing, and retiring have not. If this asymmetry is left alone, silo formation, wheel reinvention, and operational debt advance regardless of the builders' good intentions.

The response is not to stop building. It is to make reuse cheaper than reinvention, to separate prototypes from production, to make what is built visible automatically, and to name an owner before use widens. Search before you build. Register what you build. Name an owner before you widen its use. Whether these three circulate will decide whether the widening of production by AI can be sustained.

## References

- Conway, M. E. "How Do Committees Invent?" Datamation, April 1968. Full text on the author's site: [https://www.melconway.com/research/committees.html](https://www.melconway.com/research/committees.html) (The observation that an organization's structure is reflected in the structure of the systems it builds; a foundation for this paper's discussion of silo formation.)
- Brooks, F. P. The Mythical Man-Month: Essays on Software Engineering. Addison-Wesley, 1975. ISBN [0-201-00650-2](https://openlibrary.org/isbn/0201006502). (A classic on the cost structure of software production, including why adding people does not proportionally add output.)
- Cunningham, W. "The WyCash Portfolio Management System". Addendum to the Proceedings of OOPSLA '92, pp. 29-30, 1992. doi:[10.1145/157709.157715](https://doi.org/10.1145/157709.157715). Full text on the author's site: [https://c2.com/doc/oopsla92.html](https://c2.com/doc/oopsla92.html) (An early treatment of technical debt under the metaphor of debt; the term "technical debt" itself does not appear in the report. Corresponds to this paper's notion of operational debt.)
- Parnas, D. L. "On the Criteria To Be Used in Decomposing Systems into Modules". Communications of the ACM, 15(12), pp. 1053-1058, 1972. doi:[10.1145/361598.361623](https://doi.org/10.1145/361598.361623). (A classic on the criteria for dividing systems; a foundation for this paper's position of standardizing boundaries only.)
