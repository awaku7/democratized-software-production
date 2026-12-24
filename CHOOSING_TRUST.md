# Choosing and Trusting Software When Everyone Can Build
## What users and society need when anyone can publish

- Author: H. Ukawa (UAG Project)
- Status: Position paper, v0.1, published for discussion (December 3, 2026)
- This English text is the authoritative version. A Japanese translation is available as `CHOOSING_TRUST.ja.md`. Japanese version: [https://awaku7.github.io/democratized-software-production/choosing-and-trusting/ja/](https://awaku7.github.io/democratized-software-production/choosing-and-trusting/ja/)
- Companion essays: "Software Production When Everyone Can Build" (the first essay) [https://awaku7.github.io/democratized-software-production/paper/](https://awaku7.github.io/democratized-software-production/paper/) and "What New Builders Need to Build Well" (the second essay) [https://awaku7.github.io/democratized-software-production/building-well/](https://awaku7.github.io/democratized-software-production/building-well/) — the first essay treats the side of systems and organizations, the second the side of the people who build. This essay treats the side of users and society.
- A fourth essay, "A Work Is Not a Service," treats the act of publishing and its responsibility: [https://awaku7.github.io/democratized-software-production/work-or-service/](https://awaku7.github.io/democratized-software-production/work-or-service/)

## Abstract

More people can build, and more software is published. What has become scarce as a result is, on the users' side, the ability to choose and grounds for trust. In an age when AI can polish any surface, appearance no longer reveals what is inside, and the identity of the builder is hard to see. This essay organizes what users and society need. Grounds for trust are evidence that costs money, time, or effort to produce. Users need a small discipline: check the source, look at the authority requested, try things small. Society needs mechanisms of registration, reputation, and verification. And the goal is not to make everything trustworthy, but to widen the range in which trust is unnecessary — authority kept small, data kept separate, and exit always possible.

## 1. Introduction

The first essay treated the side of systems and organizations, and the second the side of the people who build. This essay is about the remaining side: users and society.

Because the cost of building has fallen, the supply of software has grown greatly. But the cost of verifying has not fallen. The first essay argued that this cost remains with builders and organizations. In fact it has one more destination: users. The more choices there are, the more the verifying that choosing requires becomes the user's burden.

A larger supply is a good thing in itself. The problem is that the clues for choosing have not kept up with the growth of supply. This essay considers how those clues are made. To state the conclusion first: the goal is not to make everything trustworthy, but to widen the range in which trust is unnecessary. Section 6 returns to this.

## 2. What is happening on the users' side

Picture one scene. You are looking for a free tool to use at work. Ten or twenty artifacts serve the same purpose; every screen is polished, every description well written, every rating four stars or more. Which of them can be trusted with important data cannot be told from appearance. Who built them cannot be told either. This is now the user's everyday situation.

- **Too many choices** — Several artifacts serve the same purpose, and the differences are invisible. The cost of searching has moved to the user.
- **Appearance reveals nothing** — Screens and text can be polished impressively by AI. A polished appearance used to be evidence of care in the making; now it says almost nothing.
- **The builder is invisible** — It is often unclear who built a thing and who answers for it. Most independent developers of the second essay are well-intentioned, but from the user's side, a well-intentioned individual and someone hiding their identity look the same.
- **Malicious artifacts mix in** — Imitations of well-known names, tools that demand excessive authority, tools that extract data. As supply grows, so does their number.
- **Ratings cannot be relied on** — Stars and reviews can be manipulated. Volume is ceasing to prove quality.

Economics has a classic for this state. In 1970, Akerlof showed that in a market where buyers cannot see quality, bad products drive out good ones — the "market for lemons." As software supply grows, the same structure is forming around users. If users cannot tell things apart, work built carefully and work built carelessly line up at the same price — usually free, plus attention. Careful building then stops paying. This is not only the users' problem; it erodes the motive to build well, and so becomes a problem for society as a whole.

## 3. What can and cannot ground trust

What, then, grounds trust? A contrast makes it clear. A hundred five-star reviews can now be bought. Three years of continuing updates cannot. Neither can a public record kept under a real name, built up over years; it cannot be made today. The difference between evidence that counts and evidence that does not lies here: evidence that costs money, time, or effort is reliable, and evidence that is cheap to produce is not. Economics calls such evidence a "signal," and holds that only signals costly to fake can be relied on (Spence, 1973).

Weak grounds:

- A polished appearance, sales copy, prompt and courteous replies alone. These are now cheap to produce.
- Star counts and review counts. They can be manipulated, and bought.
- Popularity measured in downloads alone. It can be manufactured at the start.

Stronger grounds:

- **The author's identity and history** — A real name and a continuing public history are costly to throw away. Being unable to run away is itself a ground.
- **Being continued** — Updates that continue, and a record of responses to problems. Time cannot be faked.
- **Other people's eyes** — Reviews in words, verifications, audits, by third parties. What the author does not say about themselves is a ground.
- **Registration and identity** — Being registered in a managed place, traceable to an owner. The first essay's "register what you build" is a duty of the builder and, at the same time, a ground for the user.
- **Visibility of the inside** — Code and specifications published, leaving room to verify. Being able to show is itself evidence.

## 4. A discipline for users

While the mechanisms are being built, there are things individual users can do.

- **Check the source** — Obtain things from their official place. Check that a similar name is not a different artifact.
- **Look at the authority requested** — Is the authority demanded large compared with the purpose? A tool that wants contacts, photos, and everything else has, in that alone, given a reason for suspicion.
- **Try small** — First try a thing far from important data: a photo-organizing tool on a few copied photos, not the whole library. Do not connect it to production data at once.
- **Look at the builder** — Who built it, and are they continuing it? Read the history of updates and responses.
- **Prepare an exit** — Can the data be taken out? Can you move to something else? Before trusting, check where you would go if betrayed.

None of this requires special knowledge. It is the same habit of verifying that the second essay asked of builders, now asked of users.

## 5. Mechanisms on society's side

Individual discipline is not enough. Society needs mechanisms too.

- **Places of registration** — Places where built work is registered and its owner can be found. They become what users trace back to.
- **Reputation mechanisms** — Mechanisms in which the evaluations of those who used a thing accumulate in a form resistant to manipulation. Reputation becomes, for the author, an asset that is hard to throw away, and, for the user, a ground.
- **Sharing the work of verifying** — Users cannot verify everything themselves. Checking, auditing, and certification divide the work of verifying among specialized bearers. Store review is one such mechanism, but review is an entrance check only, not a guarantee.
- **The ability to leave** — Standardized boundaries that let data and users move together to another artifact. Shared-schema efforts such as Standard.site are examples. Being able to leave substitutes for trust: if betrayal costs little because exit is possible, less trust is needed.
- **Responses to malice** — Reporting, removal from publication, and pursuit of responsibility must be possible. Raising the cost of malicious artifacts protects the whole market.

## 6. Making trust unnecessary

The goal must not be mistaken. The goal is not to make all software trustworthy. That would cost too much, and most of it cannot be verified anyway.

The goal is to widen the range in which trust is unnecessary. Keep authority small (editing one photo needs no access to contacts). Separate important data from the rest. Keep the form such that moving away is always possible. Then trust is needed only for the small remainder, and the costs of reputation and verification can be concentrated there.

Place trust in people, and route verification to mechanisms. Separating trusting from verifying is the design task on society's side.

## 7. Limits

Reputation mechanisms have a problem of coldness toward new builders. Having no history is not proof of badness, yet the absence of grounds looks like the opposite of grounds. How society receives the independent developers of the second essay depends on the design of reputation mechanisms.

Verification also has a cost, and this essay does not decide who bears it — users, the operators of places, or builders.

The balance between increasing the grounds for trust and not narrowing the freedom to build can only be resolved the way the first essay resolved it: by stages — freedom at the prototype stage, conditions at the stage where use widens.

## 8. Conclusion

In an age when anyone can build, what is scarce is the ability to choose and grounds for trust. Appearance is no ground. Grounds are evidence costly in money, time, or effort, time spent continuing, third parties' eyes, and traceable registration.

Users need a discipline of verifying; society needs mechanisms of registration, reputation, and verification. Above all, the range in which trust is unnecessary must be widened. When three things are in place — being able to choose, being able to verify, and being able to leave — the freedom to build no longer has to be bought with the users' unease.

## References

- Akerlof, G. A. "The Market for 'Lemons': Quality Uncertainty and the Market Mechanism". The Quarterly Journal of Economics, 84(3), pp. 488-500, 1970. doi:[10.2307/1879431](https://doi.org/10.2307/1879431) (The basis of Section 2: in a market where quality is invisible, bad products drive out good ones.)
- Spence, M. "Job Market Signaling". The Quarterly Journal of Economics, 87(3), pp. 355-374, 1973. doi:[10.2307/1882010](https://doi.org/10.2307/1882010) (The basis of Section 3: a signal is reliable when it is costly to fake.)
- Standard.site. "One schema. Every platform." [https://standard.site/](https://standard.site/) (An example of exit substituting for trust; Section 5.)
