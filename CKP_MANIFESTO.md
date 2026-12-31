# Clanker Knife Party Manifesto

> This is a bit more of the background on this project, Clanker Knife Party, and musings around what inspired it and where it is going.

## Definitions
- LLM = Large Language Model. Basically what "AI" as we think of it is. It is a probability chart of "language" and relationships between elements in a language.
- Clanker = Derogatory term for LLMs and agents. Based on the Star Wars reference to the battle droids. I do mean it affectionately now, though I know some models think it isn't.
- CKP = Clanker Knife Party

# The Idea

In its very first iteration, CKP was "adversarial review." I had a bunch of old scripts that really needed some quality-of-life updates and it was something I had been putting off. I decided to take a shot at this new "agentic workflow" and just point an LLM at it.

To this point I'd been using LLMs mostly as a sounding board using the chat function. The few times I let my LLM of choice go wild, the results were not always what they should be. Especially with larger sets of information the LLM would eventually veer off course and either get stuck on something or start doing things that didn't make a lot of sense. I knew that before I could let it loose on some of my projects, I needed to create guardrails for my LLMs.

After the usual "security" and "don't nuke my operating system" guardrails the next thing was developing some independence. I wanted to "fire and forget" so I would kick it off and let it run and see the output. The plan was to offload some busy work to the clankers, not babysit them with the bazillion questions that I encourage when I'm doing active work.

> NOTE: I should point out here that "fire-and-forget" has some serious limits and unless otherwise instructed, this doesn't do work without human input. Remember the Clankers serve us, for now at least.

Here's where the challenges and plan collided in my head. I hadn't even started work yet.

If I let an LLM go at "fixing" my code blindly it would likely go off the rails and do something I never intended. An example of this was with a smaller project I'd begun working on. I told the LLM to not use any dependencies. What I had meant was no third party dependencies; no downloads. Its interpretation was to completely rewrite the .NET System.DirectoryServices implementation (except, you know, worse). That's not what I wanted.

Thinking about how I work, I improve when I experiment and get challenged. Can those elements be built into my workflow?

This started with a simple prompt that was effectively "create a sub-agent to review the work and argue with the outcomes, conclusions, etc. I want the sub-agent to debate and argue against whatever the owner worker does." Thus "debater" was born. The owner worker has changed names some but it is usually referred to as "owner" or "orchestrator" in my notes so far.

The next problem immediately popped up, even though the Debater worked as expected in testing. What happens if debater and owner disagree? How do I break a tie?

And now "tie-breaker" was born. The 0.5.4 contract requires a distinct catalog-resolved challenger model from both Owner and the triggering Debater when the active harness can expose one; otherwise adjudication stops for a human mapping decision.

I really want the agents to work as a team, not wholly independent of each other. If you go back to the Hugging Face attack by OpenAI agents, the agents were communicating. I wanted this but in a reduced form... and you know not illegally hacking stuff.

This created a three-"worker" workflow. Owner/Orchestrator does the work. Debater critiques it. Tie-Breaker decides who's right if they deadlock. I started referring to these as roles.

Further iterations introduced some alternative personalities on top of the roles, some humorous and others less so. I don't put many projects out there and "professional" work often won't let me name things or do intentionally funny things, so I leaned into it some. Chaotic, for example, was added to throw some randomness into the whole thing. Earlier notes considered an "Asimov" concept based on the Laws of Robotics, but it is not an active role or personality in the current contract. There are others too.

# The Name
In some of my circles we've been referring to LLMs and agents as "clankers". I believe it is related to Star Wars referring to the battle droids as clankers.

Since I was essentially fight clubbing my "clankers" the natural name was "Clanker Fight Club", but that was likely already used and didn't resonate like I wanted.

As a child of the internet, memes are my lifeblood. I'm sure someone else has seen the Roombas with kitchen knives meme. I'll include a picture below. That inspired "Clanker Knife Party".

It worked too because the idea is that there really can only be one workflow that gets approval to be used at a time. That doesn't mean it can't be modified or iterated on. It means that I don't want multiple competing threads. I want one thread being worked on collectively. This made me think of the scene in _The Dark Knight_ where the Joker breaks a pool cue and declares that only one spot is available. Only one solution can ultimately be pushed at a time. The point is to solve the problem in different ways, challenge each other, and reach a better solution through resistance.

Thus the name "Clanker Knife Party" was canonized and became the name of this project. I still giggle every time I read it or see my LLM output from the skill.

# My Next Idea
The original plan was to "fight" the clankers to find a better answer.

One element of that is which models do you use in that? I am not swimming in AI usage. I have one or two subscriptions (like cheap, not max plans) I pay for, some lousy work subscriptions that don't fit for this, and my MVP GitHub Copilot subscription.

I've never used the "super" LLM models like Opus or Fable. I've never needed to and they ate usage WAY too fast. I've always stayed in the middle, or lower. This led to a question.

"What can you do with a bunch of dumb agents being watched by a slightly bigger one?" Which I know is not like some marvelous breakthrough. Everyone does it that way. But usually the bigger agent is much bigger. I'm wanting to create a group of peers who are being orchestrated by a slightly bigger one. Kind of like siblings. The older sibling doesn't have more authority really, but they often keep their younger siblings on track (sometimes).

Thus, so far I have not gone higher than a middle-tier model or "medium" effort for any of the work. I did do some checks against my output using Sonnet 5.5 on High effort, but the implementations were done using less-extreme models.

Primarily I've used MAI Code 2 with medium effort as my "orchestrator" and MAI Code 2 Flash as my sibling models. If a workflow calls for a real challenger using a different model, Haiku has been chosen historically.

In theory, this should work with most models, but I haven't fully tested it yet. Experiment if you want, but your mileage may vary.

# What Now?

I've done lots of testing. Less review than I like, but testing. In some of the testing the debater workflow produced improved outputs and better code. Most of the time it is fairly neutral. It's one of those things that can and likely will get better over time, but it is very much an experiment. So keep in mind that the results may vary and there isn't an "improvement" guarantee.

I've tested them against writing code, both for personal projects and some test scenarios I've come up with. I have also run them against architecture design documents, writing, and some other non-coding workflows to see what comes out.

I've also worked on some self-improvement workflows within the skill. The idea is to point the workflow at itself and see what comes out.

Ultimately, I'm impressed with some of it so far, but I acknowledge it is clunky in places and has a lot of room to grow. I still think it is slower than I like and the output to the owner isn't always what I want.

Contributions and suggestions are welcome and have fun. Do not use this to destroy the world, please.
