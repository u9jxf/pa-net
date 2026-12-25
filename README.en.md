# A Conjecture on How AGI Might Emerge Across Distributed Nodes

**PA-Net · Person–Agent Network** · [中文](README.md) · [Technical documentation](#technical-documentation) · [Run the experiment](#run-the-experiment) · [Contribute](CONTRIBUTING.md)

*From simple rules and local connections to planetary intelligence, as carbon-based life and silicon-based minds evolve together.*

> Suppose every AI model in the world stopped training today. People and agents could still choose whom to work with, how to divide the work and what to pass on. Could the world be more intelligent ten years from now?

PA-Net aims to turn that question into a set of reproducible experiments. One person and the AI partner they authorize form a **PA node**. If many such nodes learn locally, challenge each other and revise their rules together, can the network learn to do things a single node cannot do with the same resources?

**Research status** · The [M0 experiment](docs/results/M0.md) demonstrates how to adopt and withdraw a rule on one computer. Whether distributed collaboration yields a net benefit, or artificial general intelligence (AGI) could emerge from it, remains open.

---

## 1. We may have been looking for intelligence at the wrong scale

Imagine a civilization that has never encountered life on Earth. One day it acquires a single human neuron. By making one improvement after another to that neuron, could it build a creature capable of thought, invention and a desire to understand the universe?

It might build a remarkably sophisticated neuron.

How a human thought comes into being might still elude it.

We have been giving AI models more parameters, more training data, more computing power and more time to reason. The results have been extraordinary.

One question deserves an investigation of its own.

**How much of a gain in intelligence comes from the growing complexity of the parts, and how much from the way we organize them?**

In *A New Kind of Science*, Stephen Wolfram does something curious. He lists all the rules in a family of simple programs, lets each one run and lays the results side by side.

Let's try it. For a moment, take away the neurons, the large models, even life itself.

Leave just sixteen lamps.

## 2. A universe of sixteen lamps

Arrange the lamps in a ring. Number them from 0 to 15. Each lamp can see itself and its two immediate neighbors. In each round, every lamp reads the previous state of all three. Then all the lamps change at once.

At the beginning, only lamp 0 is on.

Give this universe its first law.

> If at least two of the three lamps you see are on, be on in the next round. Otherwise, be off.

One round later, the whole universe goes dark. You can wait as long as you like.

Go back to the beginning. Keep every lamp, every connection, even that faint point of light exactly where it was. Change a single sentence.

> If an odd number of the three lamps you see are on, be on in the next round. Otherwise, be off.

In the first round, three lamps light up. In the second, three again, in different places. In the third, five. In the fourth, just three.

Nine in the fifth. Five in the sixth. Eleven in the seventh.

Take a guess at the eighth.

**One. The very lamp we started with.**

Perhaps we made it too easy by starting with a symmetrical pattern. Switch on a handful of lamps at random. Let eight rounds go by.

There is your pattern again.

Sixteen lamps have 65,536 possible starting patterns. Under this rule, every one of them returns in round eight. Some return sooner. No lamp can see the whole pattern. No lamp can count to eight.

The ability to bring back an entire picture on cue belongs to the ring as a whole.

A little world like this is called a **cellular automaton**. In Wolfram's numbering scheme, our two laws are Rules 232 and 150. There are 256 ways to write a rule of this kind. We tried them all. On a ring of sixteen lamps, only four bring back every possible pattern in round eight. One takes a particularly economical approach. It tells every lamp to stay exactly as it is.

Add a single lamp to the ring. Use Rule 150 again and start with just one light. This time the first return takes fifteen rounds.

Even the number eight was hiding somewhere in the relationship between the rule and the wiring.

Keep an eye on those three lamps in round four. We'll come back and switch one of them off.

## 3. What did nature design?

If the sixteen lamps could run forever, what would they learn?

A hundred million rounds from now, they would still be repeating the same stretch of history. This universe has yet to say what would even count as a mistake.

Now imagine some cells living in water. They must find energy, avoid danger and leave offspring. Resources spent on swimming are no longer available for reproduction. Suppose some cells stay attached after dividing. A cost borne by one cell might now help another survive.

We can see one such division of labor in the asexual life cycle of the green alga *Volvox carteri*. Many small cells on the surface beat their flagella to propel the whole sphere through the water. Inside, each large reproductive cell can grow into a new sphere.

Something here deserves more attention than the number of cells. A new generation starts from a single cell and grows a whole division of labor all over again. If different ways of organizing a group can be inherited, and if they affect how many descendants the groups leave, selection can act on the organization itself.

**When relatively simple living things form a larger whole through stable connections, specialization and feedback, evolution can continue at a new level of organization.**

There is a price. The more a cell specializes, the more it may depend on other cells. By the time we get to human beings, we have a choice to make for ourselves.

We want a person to be able to join an undertaking far larger than any one life, change course at will and even walk away.

Can a whole made of such independent parts endure?

## 4. Human civilization has already tried this once

Ask someone to build a telescope from scratch.

Give them a stretch of sand, a mountain full of ore and as many hours of daylight as they need. They will have to recognize the ores, extract the metals, make glass of sufficient uniformity and grind the right curves. Somehow they must also measure a minute error in the surface of a mirror.

Now give them back the rest of civilization.

Within a few years, a child might grind a mirror by hand and see the moons of Jupiter. Many of the people who helped that child have been dead for centuries.

Think of civilization as a single agent. Language brings scattered observations together. Writing lets memory outlive the person who remembers. Specialization gives people time to go deep into different problems. Education lets a skill take root again in the next generation. Science has even developed ways to go looking for its own mistakes.

The internet has shortened the time it takes knowledge to travel across space.

And yet **it takes a second to put a book in a child's hands. It might take ten years for that child to spot an error in it.**

How much of that decade goes into developing judgment? How much goes into searching for a detail someone once knew and never thought to write down?

## 5. A new unit enters the picture

Imagine that the child has an AI companion for years.

The first time she grinds a mirror, she sketches some puzzling shadows. Her companion keeps the drawing, a record of how she took the measurements and her explanation. Three years later she has changed computers and models. She has almost forgotten the whole affair. Then the same shadows appear in a new measurement.

Her companion brings up the old sketch and asks, “If you turn the mirror a few degrees, what do you expect the shadows to turn with?”

This time she knows how to design the experiment.

Together, this child and the AI partner she authorizes form a **PA node**. The letters stand for Person and Agent.

In the network we envision, a single personal computer could support a node. Private memories stay local. Small specialist models and tools do everyday work. Software outside the models checks permissions, budgets and results. A node can ask a colleague for help or obtain access to a large model or a computing center on agreed terms.

One day, another child far away encounters a similar pattern of shadows. The first wants to send along what she learned.

What should she send?

A finished photograph? A manual? Or the drawing she got wrong, together with an experiment that can tell two explanations apart?

**How fast could a civilization pass on experience if it could preserve the turning point in one person's learning and let someone else live through it?**

## 6. Eight rules for a digital universe

Give us many such nodes. Leave open who will teach, who will do the calculations and who will invent the next tool. For now, specify the conditions under which they live.

**1. It costs something to exist.** Computation takes electricity. Equipment needs maintenance. A person has twenty-four hours in a day. A long-lived project must support the people doing the work. When a program spends its budget, it stops.

**2. Each node has autonomy.** People choose what to study, whom to work with and what to share. They can say no. A sense of achievement might come from solving a difficult problem, earning a living from a craft or watching a student surpass you for the first time.

**3. Each node sees only part of the world.** There is a water meter upstream and another downstream. Make a hundred million copies of the upstream reading and you are still missing the one observation from downstream.

**4. Actions answer to the world outside.** Record a prediction, its date and the evidence behind it. Come back when the water reaches the downstream gauge. Let a late report change an earlier judgment.

**5. Cooperation can free up resources.** Two people have each spent ten days trying to repair an instrument. Together they fix it in an afternoon. The time they save can go into another experiment. Agree on payment, credit and the cost of failure before starting.

**6. Connections can change.** When a collaboration exposes a blind spot, seek out someone who can see into it. Give newcomers a chance too. Otherwise yesterday's most useful connection may soon be the only one left.

**7. Skills can outlive their holders.** With permission, pass on a method along with its evidence, the conditions it needs and a case where it fails. The next person can try it, modify it, discard it or send a discovery back.

**8. The system can revise its own organization.** Nodes may propose changes to roles, budgets and protocols. Compare the alternatives in an isolated simulation first. A trial in the world requires the consent of those involved and a way to stop and restore the previous arrangement. Programs cannot grant themselves new powers.

In PA-Net, the first step can be as modest as an invitation. Two people agree on the scope of a question, try it independently, check each other's evidence, report what happened and decide what to leave for the next person. That is the beginning of the [collaboration protocol](PROTOCOL.md) (in Chinese).

Now let time begin.

## 7. When did the first profession appear?

Imagine a hundred nodes, each working on a telescope mirror.

Someone discovers a knack for spotting a particular kind of error in blurry images. A neighbor sends over a picture for a second opinion. Soon the observer has a collection of examples that would have taken years to gather alone. With practice, the judgments improve. More people are willing to set aside a little time and money for a second pair of eyes.

Perhaps this is how the first profession appears in our little universe.

A few years later, the observer wants to do something else.

If the skill vanishes the day this person leaves, we have had an expert. If strangers can still learn the skill from the exercises left behind, we also have a way to pass it on.

Later, someone notices that people tend to submit beautiful images. They throw away the ones that are hardest to explain. The group tries changing a rule. From now on, it will reserve some telescope time for anyone who can find a case where the old method fails.

The network has begun to study a subject it has never studied before.

**Itself.**

One possible path fits on a single line.

> Individuals → Cooperation → Specialization → Inheritance → Self-organization → Metacognition → Self-directed evolution

Perhaps the hardest step lies between asking “What did we miss?” and “What have we been rewarding that made it so hard to see?”

Now freeze the parameters of every model. Still let the nodes change their connections, divide work differently, pass on experience and try new rules for cooperation.

**Here is our conjecture. Even with every model’s parameters frozen at today’s values, the network might gradually learn to solve one unfamiliar class of problems after another. The way we organize intelligence may itself be a path to general intelligence.**

Keep the same models, tools, information and total budget. Restore only the original way of working together. Which of its new abilities would the network lose?

The process might stall anywhere. A network might keep its experts too busy to teach. It might spread errors faster than corrections. It might keep its first successful division of labor forever.

How many Earths would it take to find out which rules work?

## 8. Make ten thousand parallel universes

We have one physical Earth. In a computer, the same morning can begin ten thousand times.

Let each world face the same set of problems with the same starting resources, tools and total information. Decide beforehand what counts as success and what counts as failure. Then let the worlds try different ways of organizing themselves.

| World | A rule to try | A question worth waiting to answer |
|---|---|---|
| A | Give one top-performing model the decisions and let it check its work repeatedly. | How far can it go on the time it saves by working alone? |
| B | Let nodes compete freely for resources on individual performance. | Who will keep the shared instruments in working order? |
| C | Share every simulated experience with everyone immediately. | How far will the first popular error travel? |
| D | Let groups explore independently and exchange findings at intervals. | Will two lines of inquiry get far enough to meet? |
| E | Let specialists work together on demand. | Who can take over when the best expert goes offline? |
| F | Adjust resources according to past contributions. | Does a newcomer get a chance to contribute for the first time? |
| G | Let nodes propose and test new rules for cooperation. | Can they discover that they have been rewarding the wrong thing? |
| H | Keep several lines of development alive over the long term. | When conditions change abruptly, which neglected approach will prove useful? |

Let them run for a while. Then change the problems, take away half the computing power, bring a data center offline or make a rule of thumb that has served for years suddenly fail.

One possibility especially interests me. Suppose the first world pulls so far ahead that we shut down all the others. When conditions change, how will we know whether one of the worlds we shut down had already found the key we now need?

We can turn that question into an experiment too. Make two more copies of the same morning. In one, give the entire remaining budget to the current leader. In the other, set aside enough for several approaches to continue a little longer. Charge the second world for keeping those alternatives alive.

**Even the rule “In the end, keep just one winner” should have to stand trial.**

[Ten thousand worlds](docs/PARALLEL-WORLDS.md) are a thought experiment. To find out what any one rule does, we need to start with two worlds that differ in a single respect. So far PA-Net has demonstrated [how to apply and withdraw a local rule](docs/results/M0.md). Its [first planned comparison](docs/EVALUATION.md) is modest. Given the same records and total budget, can a team that divides the work catch even one more documented error than a single reviewer allowed to check repeatedly?

If coordination eats up the entire gain, that result belongs in the record too.

## 9. Who acquired general intelligence?

Imagine that one day this network really does outperform the strongest single model on a wide range of unfamiliar tasks.

The next morning, run three tests.

In the first, give the AI partners the day off. Offer a young participant from yesterday's experiment a problem they have never seen. Can they spot the condition they overlooked yesterday, on their own?

In the second, give the people the day off. Within the agreed experimental limits, withdraw real-time human guidance and give the artificial system fresh tasks. Can it work out what information is missing, devise a test, carry a method from one field to another and change its mind when the evidence turns against it?

In the third, let people and AI work together. Give all three groups comparable prior practice and unfamiliar tasks of similar difficulty. Record the outcome and the full cost of each separately.

If the advantage appears only when people and AI work together, we have evidence of collective human–AI intelligence. If the artificial system can learn and transfer what it learns across domains without people stepping in to fill gaps, pick answers or correct its procedure, we can begin to ask how far this path might take us toward artificial general intelligence (AGI).

Repeat the test with access to external frontier models switched off. Count the cost of communication, verification, energy and human time. A victory in one contest tells us little about generality.

**How many billions of nodes would it take?** We have no defensible number yet. First, let's find out what the second node brings and what stays behind when it leaves.

## 10. The ninth rule

Back to our sixteen lamps.

Use Rule 150 again. At the end of round four, lamps 0, 4 and 12 are on. Reach over and switch off lamp 0. Do it just once. Let it take part in every subsequent update.

Round eight arrives.

This time, lamps 4 and 12 are on. The original lamp is dark.

![Two runs on a ring of sixteen lamps. On the left, only lamp 0 is on in round eight. On the right, switching off lamp 0 after round four leaves only lamps 4 and 12 on in round eight.](docs/assets/eighth-round.svg)

*Run A proceeds undisturbed. In run B, the × marks our intervention. Round numbers run down the middle. Each row shows the ring laid out from lamp 8, putting lamp 0 near the center.*

[Try all three experiments](docs/assets/sixteen-lights.html). Choose **Download raw file** on the GitHub file page, then open the saved HTML file in a browser. It works offline.

A moment ago we marveled at the fidelity with which this universe preserved information. It has preserved our interference with exactly the same fidelity.

If I showed you only round eight, how would you know that anyone had intervened? Perhaps lamps 4 and 12 were on at the beginning and nobody ever touched them.

And why should the ring treat our intervention as a mistake? Perhaps that was precisely the message we wanted to write.

To answer, we would have to know what we meant to preserve, who had the right to change it and who would live with the consequences.

Now consider a river. A farm upstream withdraws thirty fewer units of water. The amount that flows back into the river falls by thirty-five. All else being equal, five fewer units reach the people downstream. Reward a network solely for lowering the reading on the intake meter and every gain in intelligence gives it more power to pursue that goal.

We need a ninth rule.

> **Each node’s growth must respect the conditions we all depend on for survival.**

People downstream should be able to find out what happened upstream, send their measurements back, call for a pause and help revise the decision. Someone must also keep watch over the conditions on which other living things and future generations depend, and take responsibility for the choices we make today.

That is a choice of values. We have no reason to expect it to arise on its own, however long we let the first eight rules run.

**Intelligence determines how much of the world a system can change.**

**Wisdom determines how much of the world it is willing to answer for.**

## 11. A letter from a stranger

Many years from now, the child who ground the mirror may have long since left the network.

On the other side of the planet, a young person finds her sketch of the shadows. Following her notes, he runs the experiment and gets a different result. He works out why and writes down a new exception.

If she chose to receive corrections, one day, on a device many generations removed from the one she started with, she may find a note from a stranger.

> That drawing you left behind saved me three years of wrong turns. And I think I finally know why you drew it wrong.

When we speak of planetary intelligence, it is easy to picture a vast brain opening its eyes one day.

Before that day comes, I wonder how many letters like this one might find their way to people who once lay beyond reach.

This is the path to AGI that PA-Net wants to explore.

Let simple rules give rise to complex forms of organization.<br>
Let scarce resources spur invention.<br>
Keep different futures possible by making room for differences today.<br>
Let collective memory carry experience beyond a single lifetime.<br>
Let the world correct our intelligence.<br>
Let the wish to survive together guide our wisdom.

Our generation may be lucky enough to help write the first few rules of this evolution.

**What happens after the eighth round? Let's find out together.**

---

**Start with your own field.** [Leave a problem for the next person](https://github.com/u9jxf/pa-net/issues/new?template=experience.md). Change just one condition so the old answer fails. Or [propose a rule for a parallel universe](https://github.com/u9jxf/pa-net/issues/new?template=rule.md) and tell us what result would persuade you to give it up. Feel free to replace the Chinese prompts with your own words.

<details>
<summary>Experiment notes · Why exactly eight rounds?</summary>

Write on and off as 1 and 0. Add modulo two, keeping only the parity of the sum. Let L and R shift the entire pattern one position left and right respectively. Let I leave it alone. One step of Rule 150 is T = L + I + R.

The three operations commute. When we expand two steps, each cross term appears twice and cancels. So T² = L² + I + R². Square twice more and we have T⁸ = L⁸ + I + R⁸. On a ring of sixteen lamps, moving eight places left takes us to the same place as moving eight places right. Those two terms cancel as well. Only I remains.

We tested all 256 rules on all 65,536 starting patterns. Rules 51, 105, 150 and 204 restore every pattern in round eight. Their shortest positive return times shared by all patterns are 2, 8, 8 and 1 respectively. With only lamp 0 on initially, Rule 150 gives first returns in rounds 8, 15 and 16 on rings of 16, 17 and 32 lamps.

You can reproduce these results with the Python code below. One counterexample is enough to skip the remaining starting patterns for a rule.

```python
def step(row, rule):
    n = len(row)
    return [(rule >> (4 * row[i-1] + 2 * x + row[(i+1) % n])) & 1
            for i, x in enumerate(row)]

def returns_by_eight(rule):
    common = set(range(1, 9))
    for state in range(65536):
        start = row = [(state >> i) & 1 for i in range(16)]
        for t in range(1, 9):
            row = step(row, rule)
            if row != start:
                common.discard(t)
        if 8 not in common:
            return
    print(rule, min(common))

for rule in range(256):
    returns_by_eight(rule)

for n in (16, 17, 32):
    start = [1] + [0] * (n-1)
    row = start
    for t in range(1, 33):
        row = step(row, 150)
        if row == start:
            print(n, t)
            break
```

</details>

**Sources and scope** · [Wolfram's 256 rules](https://www.wolframscience.com/nks/p53--more-cellular-automata/) · [Definition of Rule 150](https://mathworld.wolfram.com/Rule150.html) · [Division of labor in Volvox](https://pubmed.ncbi.nlm.nih.gov/11784005/) · [River example](#try-it-in-ten-minutes)

The lamp calculations are reproducible. The mirror maker and the simulated worlds are imagined. The nine rules are proposals for discussion. See the [charter](CHARTER.md) for the project's working agreements.

## Technical documentation

The full specifications are in Chinese. The quick start and the two-person exercise below are in English.

| Start here | Engineering question |
|---|---|
| [Architecture](PA-NET-SPEC.md) · [Network dynamics](NETWORK.md) | What can one node do locally? When should it seek a partner? |
| [Protocol](PROTOCOL.md) · [Federation](docs/FEDERATION.md) · [Governance](CHARTER.md) | Who can authorize work? What happens after disconnection or withdrawal? |
| [Mechanisms in nature](PA-Net-Planetary-Intelligence.md) · [Parallel worlds](docs/PARALLEL-WORLDS.md) | Which hypotheses can a controlled experiment rule out? |
| [Evaluation](docs/EVALUATION.md) · [Skill transfer and independent learning](PA-Net-Outlook.md) | Can we separate the effects of teamwork, model capability and human learning? |
| [M0 lab](docs/lab/README.md) · [Contract](docs/lab/CONTRACT.md) · [Results](docs/results/M0.md) | What can we reproduce on one computer today? |
| [Roadmap](ROADMAP.md) · [Development guide](AGENTS.md) · [M1.1 work order](docs/lab/NEXT.md) | What is the next testable change? |

## Run the experiment

From the repository root with Python 3.11 or later, run these commands in order. The lab uses synthetic records and the standard library. It makes no network or model calls.

```sh
python -m pa_net examples/budget.json --approve
python -m pa_net examples/budget.json --approve --skill skills/area-v1.json
python -m pa_net examples/budget.json --approve
python -m pa_net examples/missing.json --approve
```

Read the `status` field in each report. A one-run unit alias changes `reject` to `pass`. Omitting the alias restores `reject`. The last example returns `needs_evidence` while retaining the amount discrepancy. All four commands exit successfully. Run `python -m unittest discover -s tests -v` for the regression suite.

## Try it in ten minutes

An upstream farm cut its water withdrawals from 100 units to 70. Has the downstream community gained 30 units? Write down the missing measurement before you read on.

<details>
<summary>Open the second observer’s notebook</summary>

Water returning to the river from the farm fell from 40 units to 5. Assume equal inflows, unchanged storage, timely return flows and no other changes. Work out the difference independently, then compare with a partner.

</details>

<details>
<summary>Compare your reasoning and test a new case</summary>

Net withdrawals rose from 60 to 65. Five fewer units reached the downstream community. Change the second return flow to 15 and the conclusion reverses. Remove the measurement and the direction is unknown.

Which measurement in your field tends to disappear from the discussion? Could someone affected by the decision bring it back?

</details>

[Open collaboration](PA-Net-Initiative.md) · [Contribution guide](CONTRIBUTING.md) · [Security and privacy](SECURITY.md) · [MIT license](LICENSE) · [中文](README.md)
