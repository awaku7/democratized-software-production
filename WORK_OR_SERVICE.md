# A Work Is Not a Service
## The responsibility of publishing when everyone can build

- Author: H. Ukawa (UAG Project)
- Status: Position paper, v0.1, published for discussion (December 25, 2026)
- This English text is the authoritative version. A Japanese translation is available as `WORK_OR_SERVICE.ja.md`. Japanese version: [https://awaku7.github.io/democratized-software-production/work-or-service/ja/](https://awaku7.github.io/democratized-software-production/work-or-service/ja/)
- Companion essays: "Software Production When Everyone Can Build" (the first essay) [https://awaku7.github.io/democratized-software-production/paper/](https://awaku7.github.io/democratized-software-production/paper/), "What New Builders Need to Build Well" (the second essay) [https://awaku7.github.io/democratized-software-production/building-well/](https://awaku7.github.io/democratized-software-production/building-well/), and "Choosing and Trusting Software When Everyone Can Build" (the third essay) [https://awaku7.github.io/democratized-software-production/choosing-and-trusting/](https://awaku7.github.io/democratized-software-production/choosing-and-trusting/) — this essay treats the act of publishing, which lies on the boundary between the people who build and the people who use.

## Abstract

After the cost of building fell, the cost of publishing fell too. People whose main work is not development now publish new services one after another. Publishing itself is not the problem. The problem is presenting a work — something that may simply be made and be done — in the shape of a service, which carries promises: to continue, to protect, to repair. This essay organizes the responsibility of publishing. It separates the names by stage — work, prototype, service. It asks that whoever takes the name of a service answer, at publication, a set of questions: what data is held, what was thought about security, how far testing went, who answers for it, and what happens when it ends. And it writes for two kinds of readers: those about to publish, and those who already have. For the second kind it offers not blame but a form of responsibility that can still be built afterwards. It also treats, directly, why published services so often go unused.

## 1. Introduction

Lately there are more cases of people whose main work is not development calling themselves digital creators and proudly publishing new services. Publishing with energy is not a bad thing; youth and momentum are also strengths.

Yet looking at what gets published, one often pauses. How far was security considered? How far was it tested? What happens to the data entrusted to it? Asked these questions, the answers often do not come.

This essay does not say "do not publish." Publishing carries a responsibility different from exhibiting a work. Its purpose is to organize the shape of that responsibility in the publisher's own terms.

## 2. What fell: the costs of building and of publishing

The first essay argued that only the cost of building has fallen, while the costs of verifying, protecting, and continuing have not. The same has happened with publishing.

A place to put things is free, the steps of publishing are carried by tooling, and the means of announcing are at hand. The cost of publishing has fallen as far as the cost of building. What has not fallen is everything after publication: protecting, repairing, answering, continuing. Those costs are what they always were.

So now only the moment of release is cheap, and nothing beyond it. Being able to release with momentum and being able to keep releasing are different things.

## 3. A work is not a service

A work belongs to its maker. It may be made, shown, and done. Receiving impressions is enough; there is no promise to repair it tomorrow.

A service is a promise to its users. In the form of "you may use this," "your data may be entrusted to it," "if you are in trouble, come here," users entrust their time and their data. The side that receives them expects, without being told, that the service will continue, will protect, and will be repaired when broken.

The problem is presenting a work in the shape of a service. Even if the author intends a work, if the name and shape are those of a service, users treat it as one. A promise is born even when the author never felt they made one. A creator (one who makes) and an operator (one who takes on the promise) are different roles. The moment something is named a service, its author has also become its operator.

## 4. Separate the names

The first response is to separate the stages of publication by name.

- **Work** — Something made to be shown. It may be usable, but there is no promise to continue.
- **Prototype** — A stage of being tried. "It is not known whether this can continue," written honestly.
- **Service** — Published with the promise to continue.

![The stages of naming](work-or-service/stages.svg)

Figure: the stages of naming. The responsibility borne grows further down.

Users can adjust their expectations by the name. Authors need carry only the responsibility that matches the name they took. When in doubt, take the name one stage lower; raising it later is always possible.

An honest name also builds trust. Writing "this is a prototype; it is not known when it will end" gives up the appearance of size, and is close to what the third essay called evidence that costs money, time, or effort. Forms for showing the stage already exist: [early-access labels](https://partner.steamgames.com/doc/store/earlyaccess) in game stores and beta markings do exactly this, and people still come to things named as unfinished.

## 5. Whoever names it a service has questions to answer

Whoever takes the name of a service should, at publication, have answers to the following. This is not an audit. It is self-declaration and display.

- What data is entrusted to it? Where is it kept, and who can see it?
- What was thought about security? What is protected, and what cannot be?
- How far was it tested? Only normal operations, or failure cases too?
- Who answers for it? Where does one go when in trouble?
- When it ends, what happens to the entrusted data? Can it be taken out?
- Are the code and the history of its changes under the author's own control? If they live only inside a tool, can they be taken out?
- Can the code be seen from outside? Can it at least be placed in a public repository (secrets excluded)?

Here is a filled-in example, for a small posting service at the prototype stage.

- Name: Prototype. Whether it continues will be decided by how it is used.
- Data held: Email addresses and posted content only. No payment information.
- Security: Keys are not written in the code; authority is kept to the minimum needed. Reports of holes go to the contact below.
- Testing: Normal operations, unusual inputs, and mid-way failures were checked. Behavior under growth in use is unchecked.
- Who answers, and where: The author. Contact at the bottom of this page.
- When it ends: Notice one month ahead, and posted content can be taken out as files.
- History: The code and the history of its changes are kept in the author's repository.
- Publication: The code is placed in a public repository (no secrets included).

This much writing is enough for the user's side to judge. No grand document is needed. If the code itself is public as well, third-party eyes can enter, and if the author cannot continue, someone else can take over. What can be rebuilt cheaply is no longer worth hiding; what keeps the value of being kept is the other side — keys, data, and time spent continuing.

Declarations can be lied about. But if a declaration is public and tied to reputation, the cost of lying rises. Not answering is itself information for the user's side.

Declaration and display already operate at scale. [Google Play's Data safety](https://support.google.com/googleplay/android-developer/answer/10787469?authuser=86&hl=iw) has, since 2022, required every app to declare what data it collects and how it protects it, and shows the answers on the store listing; accuracy is the developer's responsibility, and discrepancies bring enforcement. Even the placing of a contact has a standard: [security.txt](https://www.rfc-editor.org/rfc/rfc9116) (RFC 9116), a file at a fixed location carrying a contact and an expiry, with only two required fields.

## 6. What AI alone cannot yet do

There are two ways of building. With mechanisms that build inside a browser and publish as-is, the code lives only inside them, and the author may hold no history of its changes. What breaks cannot be rolled back, and if the mechanism's service ends, everything disappears. Version control is the lowest layer of record-keeping, and security and testing stand on top of it.

The other way uses an agent that runs on one's own machine, such as Claude Code. Today even amateurs use the same agents as professionals, and the code and its history stay at hand. History-keeping, testing, and key checks can all be done by the agent, if asked. The gap in building tools has nearly closed.

Yet the problem remains; only its shape has changed. What remains is not inability, but not asking, and being unable to judge. An agent does quickly what it is asked. If it is never asked what to protect and how far to verify, those parts stay blank all the way to publication. Publication and accidents both happen at agent speed; publishing with a key still inside only gets faster.

Can everything, then, be left to AI? At present, only half of it.

Some parts will be solved as tools improve: finding common holes (embedded keys, missing authority checks), and producing tests for edge cases in volume. AI is becoming rapidly better at these.

Other parts remain structurally.

- **Deciding what to protect** — This cannot be decided without the context of what data the service handles, and for whom. Unless asked, AI does not even begin to think about it.
- **Deciding how far is enough** — Security and testing can be extended without limit. Drawing the line is the judgment of the one who bears the result.
- **Independent verification** — Having the AI that built a thing verify it shares the assumptions of the building; the places that leak coincide.
- **Bearing the result** — After an incident, responding, explaining, and repairing belong to the human side.

What is difficult, then, is not writing safe code, but deciding and bearing. Whoever names something a service must hold this part themselves.

## 7. Why they go unused

Even after publishing, people often do not come. This, too, should be written directly.

- **It did not begin from a need** — What began from something the author wanted to make has its reason to be used only inside the author. It is not tied to a difficulty on the users' side.
- **It is never found** — Publishing alone puts it in front of no one. In an age of abundant supply, being buried is the norm. Effort to announce, registration, and places to be found are needed.
- **There are no grounds for trust** — As the third essay argued, appearance alone does not get a thing chosen. The more important the data involved, the more a thing without grounds is avoided.
- **It does not continue** — When updates stop, people leave. Popularity is not a moment's event but the result of continuing.
- **There are many like it** — New to the maker may be, to the user, the fourth or fifth of the same thing.

Being unused, however, is not proof of poor quality. Timing, announcement, and luck all play their parts. Popularity and quality are different things.

One more important point. Even in a service no longer used, the users' data remains. Absence of popularity and absence of responsibility are different things. Toward what was entrusted, responsibility continues even if no one comes.

## 8. For those about to publish

- Choose the name: work, prototype, or service.
- If you take the name of a service, answer the questions of Section 5 before publishing.
- If the shape holds other people's data, decide security and the handling at the end first.
- When in doubt, take the name one stage lower. Raising it can be done later.

## 9. For those who already have

For those who have already published, this essay offers not blame but a form of responsibility that can still be built. It can be repaired from the moment it is noticed.

- **Check first** — The data being held, the authority being requested, where the keys are. The safety of current users comes first. Move the code and its history under your own control as well. Place the code in a public repository (secrets excluded).
- **Match the name to the reality** — If it is really a prototype, rewrite it to say so. An honest correction reads to users as sincerity.
- **Name who answers, and where to reach them** — So that trouble has a destination.
- **Add tests and records** — Not everything at once; leave what has been verified, from where it was verified.
- **If it cannot continue, decide how it ends** — Announce it, make the data takeable, and if possible look for someone to hand over to. Silent abandonment is the worst form.

## 10. What the tooling side can do

The AI and platforms that help with publishing can also do things.

- Put the questions of Section 5 to the author, just before publication.
- Check automatically where keys are kept and how wide authority runs; mechanisms such as [GitHub's secret scanning](https://docs.github.com/en/enterprise-server@3.14/code-security/concepts/secret-security/about-push-protection), which find embedded keys before publication and stop them, already operate.
- Provide safe defaults, and report dangerous settings with their reasons.
- Make the stage name (work, prototype, service) a choice in the form of publication.
- Separate the AI that builds from the AI that verifies.

Tools that push the back toward publishing should hand over the responsibility of publishing along with it.

## 11. Limits

The responses in this essay are not compulsion. Under compulsion, people publish in places that cannot be seen. Lies in declarations cannot be prevented entirely. And even if names are separated, users may not read them. Still, with stages, declarations, and checking in place, misunderstanding and harm can be reduced, and the shape can come closer to one in which honest authors are not the losers. Whether popularity comes cannot be guaranteed by anything in this essay; that belongs to need, announcement, and luck, a different matter from responsibility.

## 12. Conclusion

A work is not a service. A work may be made and be done; a service is a promise to its users. Now that the costs of building and of publishing have fallen, what is scarce is not the momentum to release, but a form of responsibility that matches the name taken.

Separate the names. Whoever names it a service, answer the questions. Whoever has already published, check, correct, and if it cannot continue, end it properly.

Not "do not publish," but "having published, bear it." Building that shape is the condition for the freedom to build to last.

## References

- Brooks, F. P. The Mythical Man-Month: Essays on Software Engineering. Addison-Wesley, 1975. ISBN [0-201-00650-2](https://openlibrary.org/isbn/0201006502) (The classic on the difficulty of continuing.)
- Cunningham, W. "The WyCash Portfolio Management System". Addendum to the Proceedings of OOPSLA '92, pp. 29-30, 1992. doi:[10.1145/157709.157715](https://doi.org/10.1145/157709.157715) (An early treatment, under the metaphor of debt, of interest on what is put off; the structure of postponing protection and repair runs through this essay's "costs after publishing." Full text on the author's site: [https://c2.com/doc/oopsla92.html](https://c2.com/doc/oopsla92.html))
- Foudil, E. and Shafranovich, Y. "A File Format to Aid in Security Vulnerability Disclosure". RFC 9116, IETF, April 2022. [https://www.rfc-editor.org/rfc/rfc9116](https://www.rfc-editor.org/rfc/rfc9116) (The security.txt standard: a contact and an expiry at a fixed location; only two fields, Contact and Expires, are required.)
