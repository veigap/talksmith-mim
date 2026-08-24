---
source_file: cognition-dont-build-multi-agents
source_type: web-capture
ingested_at: 2026-08-24
---

# Don't Build Multi-Agents — Cognition (Walden Yan)

## Provenance
- Original location: `research/web/cognition-dont-build-multi-agents/`
- Format: web capture (`page.md` from `original.html`, 169.849 bytes; 14 assets)
- URL: https://cognition.com/blog/dont-build-multi-agents
- Author / source: Walden Yan — Cognition (makers of Devin)
- Date of original: 06.12.25 (June 12, 2025)
- Captured: 2026-08-24T15:56:54Z · HTTP 200
- Extraction quality: **good** — full article body recovered, including both stated principles, all five inline diagrams and the closing sections. Trailing "Articles" carousel (nine unrelated Cognition post thumbnails) is boilerplate.

## Key claims

- **The thesis is contrarian and blunt**: multi-agent architectures are the *wrong* way to build agents in 2025. The post names OpenAI's `swarm` and Microsoft's `autogen` as libraries that "actively push concepts which I believe to be the wrong way of building agents."
- Reliability in long-running agents is fundamentally a **context engineering** problem, not an architecture-shopping problem. "Context engineering … is effectively the #1 job of engineers building AI agents."
- **Principle 1** — "Share context, and share full agent traces, not just individual messages."
- **Principle 2** — "Actions carry implicit decisions, and conflicting decisions carry bad results."
- These two principles are "so critical, and so rarely worth violating, that you should by default rule out any agent architectures that don't abide by them."
- The canonical failure: a task is split among subagents that each carry a slightly different reading of the goal, and the merging agent inherits the miscommunication. Sharing the original task text is *not* enough, because the multi-turn conversation and prior tool calls also shape interpretation.
- Even with full shared context, parallel subagents still fail — because **their actions embed decisions the other subagents cannot see**. Two subagents produce work built on conflicting unstated assumptions.
- The recommended default is the **single-threaded linear agent**: continuous context, no splits.
- For genuinely long tasks that overflow the context window, the recommended escalation is a **dedicated context-compression model** that distills history into key details, events and decisions — "This is *hard to get right*." Cognition has fine-tuned a smaller model for exactly this.
- Agents cannot yet do what human engineers do when they hit a merge conflict — talk it out. "Agents today are not quite able to engage in this style of long-context proactive discourse with much more reliability than you would get with a single agent."
- Cross-agent context passing is an unsolved problem that nobody is dedicating serious effort to; the author expects it to "come for free as we make our single-threaded agents even better at communicating with humans."

## Definitions and terminology

- **Context engineering** — the successor to prompt engineering: doing prompt construction "automatically in a dynamic system" rather than by hand. Named the #1 job of agent engineers.
- **Single-threaded linear agent** — one agent, one continuous context, no parallel branches.
- **Edit apply model** — a 2024 pattern where a large model emits a markdown description of a code change and a small model rewrites the file. Cited as an example of decision/action split that produced faulty results; largely superseded by single-model edits.
- **Claude Code subagents** (as of June 2025) — a *disciplined* use of subagents: never parallel with the main agent, and tasked only with answering questions, never writing code. The benefit is keeping investigative work out of the main agent's history.

## Evidence and examples

- **The Flappy Bird example** (the article's core illustration, quoted verbatim below): Task "build a Flappy Bird clone" → Subtask 1 "build a moving game background with green pipes and hit boxes" → Subtask 2 "build a bird that you can move up and down". Subagent 1 misreads and builds a Super Mario Bros-looking background; subagent 2 builds a bird that neither looks nor moves like Flappy Bird. The final agent must reconcile two miscommunications.
- **The revised architecture** (context shared to all subagents) still fails: the bird and the background come out in "completely different visual styles" — the actions each subagent took were "based on conflicting assumptions not prescribed upfront."
- **The React analogy**: HTML in 1993 → React in 2013 → React dominant by 2025, because React was a *philosophy*, not a scaffold. Agent-building in 2025 is still at the "raw HTML & CSS" stage — no standard has emerged.
- **Prior art cited as insufficient**: generative-agent simulations (arXiv 2304.03442) and MetaGPT are referenced as long-running exploration of multi-agent collaboration; the verdict is that in 2025 they "only result in fragile systems."

## Inconsistencies / open questions

- **This source directly contradicts the Anthropic multi-agent-research post** captured in `anthropic-multi-agent-research.web.md` — Anthropic reports a 90.2% eval improvement from an orchestrator-worker multi-agent architecture, Cognition argues the architecture is fragile by construction. Both are defensible: Anthropic's domain is *read-only, breadth-first research* (highly parallelizable, subagents return distilled findings); Cognition's domain is *code*, where actions mutate shared state and implicit decisions collide. Anthropic itself concedes the point — "most coding tasks involve fewer truly parallelizable tasks than research." This tension is the single most valuable thing in the corpus for the talk's abstract-coordination half.
- The post is dated June 2025 and explicitly time-stamps its claims ("in 2025", "As of June 2025"). It predicts the constraint will lift. Any slide quoting it should carry the date.
- Cognition is a commercial vendor (Devin); the post ends with a product pitch and a recruiting call. Read as an argued position, not a neutral study.
- Cognition offers no quantitative evidence — no eval numbers, no benchmark. The argument is entirely from principle and example, in contrast to Anthropic's measured claims.
- The article never addresses **governance or auditability** — its axis is reliability only. The talk's ticket-as-governance thread is orthogonal to, not refuted by, this argument.

## Images / diagrams

All bytes are on disk in the companion folder. Depictions below are inferred from the surrounding article text and the `alt` attribute (all five carry the same generic alt "Don't Build Multi-Agents"), so each is marked pending until Phase 2 transcribes them.

- `cognition-dont-build-multi-agents.web/images/fig1-parallel-subagents.png`
  - Provenance: first inline diagram, illustrating the naive architecture — task broken into parts, subagents started on those parts, results combined at the end. Source: `cdn.sanity.io/…/721e44474051c62156e15b5ffb1a249c996f0607-1404x1228.png`
  - <!-- pending: process_images -->
- `cognition-dont-build-multi-agents.web/images/fig2-subagents-with-shared-context.png`
  - Provenance: second inline diagram, the revision where each subagent receives the previous agents' context — still fails on conflicting implicit decisions. Source: `…e3bdf57c10a9b6c4531b93a10fb79a712464c712-1408x1232.png`
  - <!-- pending: process_images -->
- `cognition-dont-build-multi-agents.web/images/fig3-single-threaded-linear-agent.png`
  - Provenance: third inline diagram, the recommended default — a single-threaded linear agent with continuous context. Source: `…06f64ae3557594588f702b2608d43564edc98c3d-1404x1230.png`
  - <!-- pending: process_images -->
- `cognition-dont-build-multi-agents.web/images/fig4-context-window-overflow.png`
  - Provenance: fourth inline diagram, the failure mode of the linear agent — very large tasks overflow the context window. Source: `…4a36b048810fb2cba4ee4055ed2d3c80f188befc-1394x1218.png`
  - <!-- pending: process_images -->
- `cognition-dont-build-multi-agents.web/images/fig5-context-compression-model.png`
  - Provenance: fifth inline diagram, the proposed fix — a dedicated LLM that compresses action/conversation history into key details, events and decisions. Source: `…836a7407ddf3dfacc0715c0502b4f3ffc7388829-1406x1230.png`
  - <!-- pending: process_images -->
Nine site-boilerplate thumbnails follow, from the "Articles" carousel at the foot of the page. Each links an unrelated Cognition blog post; all were served through the Next.js image proxy, saved by the fetcher as `image*.bin`, and given a `.jpg` extension here from their magic bytes. Preserved for completeness; no expected slide use.

- `cognition-dont-build-multi-agents.web/images/thumb-01-estimating-productivity.jpg`
  - Provenance: "Articles" carousel thumbnail for "Estimating the Productivity of an Autonomous AI Software Engineer (06.04.26)".
  - <!-- pending: process_images -->
- `cognition-dont-build-multi-agents.web/images/thumb-02-ai-productivity-guarantee.jpg`
  - Provenance: "Articles" carousel thumbnail for "AI should earn its keep: Introducing the AI Productivity Guarantee (06.04.26)".
  - <!-- pending: process_images -->
- `cognition-dont-build-multi-agents.web/images/thumb-03-devin-desktop.jpg`
  - Provenance: "Articles" carousel thumbnail for "Introducing Devin Desktop (06.02.26)".
  - <!-- pending: process_images -->
- `cognition-dont-build-multi-agents.web/images/thumb-04-more-devins-more-places.jpg`
  - Provenance: "Articles" carousel thumbnail for "More Devins in More Places (05.27.26)".
  - <!-- pending: process_images -->
- `cognition-dont-build-multi-agents.web/images/thumb-05-devin-in-windsurf.jpg`
  - Provenance: "Articles" carousel thumbnail for "Devin in Windsurf (04.15.26)".
  - <!-- pending: process_images -->
- `cognition-dont-build-multi-agents.web/images/thumb-06-swe-1-6-preview.jpg`
  - Provenance: "Articles" carousel thumbnail for "An Early Preview of SWE-1.6 and Research Update (03.01.26)".
  - <!-- pending: process_images -->
- `cognition-dont-build-multi-agents.web/images/thumb-07-cognition-uses-devin.jpg`
  - Provenance: "Articles" carousel thumbnail for "How Cognition Uses Devin to Build Devin (02.27.26)".
  - <!-- pending: process_images -->
- `cognition-dont-build-multi-agents.web/images/thumb-08-cognition-for-government.jpg`
  - Provenance: "Articles" carousel thumbnail for "Introducing Cognition for Government (02.25.26)".
  - <!-- pending: process_images -->
- `cognition-dont-build-multi-agents.web/images/thumb-09-devin-2-2.jpg`
  - Provenance: "Articles" carousel thumbnail for "Introducing Devin 2.2 (02.24.26)".
  - <!-- pending: process_images -->

## Raw / preserved excerpts

> **Principles of Context Engineering**
>
> We'll work our way up to the following principles:
>
> 1. Share context
> 2. Actions carry implicit decisions

> HTML was introduced in 1993. In 2013, Facebook released React to the world. It is now 2025 and React (and its descendants) dominates the way developers build sites and apps. Why? Because React is not just a scaffold for writing code. It is a philosophy. By using React, you embrace building applications with a pattern of reactivity and modularity, which people now accept to be a standard requirement, but this was not always obvious to early web developers.
>
> In the age of LLMs and building AI Agents, it feels like we're still playing with raw HTML & CSS and figuring out how to fit these together to make a good experience. No single approach to building agents has become the standard yet, besides some of the absolute basics.

> In some cases, libraries such as https://github.com/openai/swarm by OpenAI and https://github.com/microsoft/autogen by Microsoft actively push concepts which I believe to be the wrong way of building agents. Namely, using multi-agent architectures, and I'll explain why.

> Let's start with reliability. When agents have to actually be reliable while running for long periods of time and maintain coherent conversations, there are certain things you must do to contain the potential for compounding errors. Otherwise, if you're not careful, things fall apart quickly. At the core of reliability is Context Engineering.

> In 2025, the models out there are extremely intelligent. But even the smartest human won't be able to do their job effectively without the context of what they're being asked to do. "Prompt engineering" was coined as a term for the effort needing to write your task in the ideal format for a LLM chatbot. "Context engineering" is the next level of this. It is about doing this automatically in a dynamic system. It takes more nuance and is effectively the #1 job of engineers building AI agents.

> Take an example of a common type of agent. This agent
>
> 1. breaks its work down into multiple parts
> 2. starts subagents to work on those parts
> 3. combines those results in the end
>
> This is a tempting architecture, especially if you work in a domain of tasks with several parallel components to it. However, it is very fragile. The key failure point is this:

> Suppose your **Task** is "build a Flappy Bird clone". This gets divided into **Subtask 1** "build a moving game background with green pipes and hit boxes" and **Subtask 2** "build a bird that you can move up and down".
>
> It turns out subagent 1 actually mistook your subtask and started building a background that looks like Super Mario Bros. Subagent 2 built you a bird, but it doesn't look like a game asset and it moves nothing like the one in Flappy Bird. Now the final agent is left with the undesirable task of combining these two miscommunications.

> This may seem contrived, but most real-world tasks have many layers of nuance that all have the potential to be miscommunicated. You might think that a simple solution would be to just copy over the original task as context to the subagents as well. That way, they don't misunderstand their subtask. But remember that in a real production system, the conversation is most likely multi-turn, the agent probably had to make some tool calls to decide how to break down the task, and any number of details could have consequences on the interpretation of the task.

> *Principle 1*
> Share context, and share full agent traces, not just individual messages

> Unfortunately, we aren't quite out of the woods. When you give your agent the same Flappy Bird cloning task, this time, you might end up with a bird and background with completely different visual styles. Subagent 1 and subagent 2 cannot not see what the other was doing and so their work ends up being inconsistent with each other.
>
> The actions subagent 1 took and the actions subagent 2 took were based on conflicting assumptions not prescribed upfront.

> *Principle 2*
> Actions carry implicit decisions, and conflicting decisions carry bad results

> I would argue that Principles 1 & 2 are so critical, and so rarely worth violating, that you should by default rule out any agent architectures that don't abide by them. You might think this is constraining, but there is actually a wide space of different architectures you could still explore for your agent.
>
> The simplest way to follow the principles is to just use a single-threaded linear agent:
>
> Here, the context is continuous. However, you might run into issues for very large tasks with so many subparts that context windows start to overflow.

> To be honest, the simple architecture will get you very far, but for those who have truly long-duration tasks, and are willing to put in the effort, you can do even better. There are several ways you could solve this, but today I will present just one:
>
> In this world, we introduce a new LLM model whose key purpose is to compress a history of actions & conversation into key details, events, and decisions. This is *hard to get right.* It takes investment into figuring out what ends up being the key information and creating a system that is good at this. Depending on the domain, you might even consider fine-tuning a smaller model (this is in fact something we've done at Cognition).
>
> The benefit you get is an agent that is effective at longer contexts. You will still eventually hit a limit though. For the avid reader, I encourage you to think of better ways to manage arbitrarily long contexts. It ends up being quite a deep rabbit hole!

> If you're an agent-builder, ensure your agent's every action is informed by the context of all relevant decisions made by other parts of the system. Ideally, every action would just see everything else. Unfortunately, this is not always possible due to limited context windows and practical tradeoffs, and you may need to decide what level of complexity you are willing to take on for the level of reliability you aim for.

> *Claude Code Subagents*
> As of June 2025, Claude Code is an example of an agent that spawns subtasks. However, it never does work in parallel with the subtask agent, and the subtask agent is usually only tasked with answering a question, not writing any code. Why? The subtask agent lacks context from the main agent that would otherwise be needed to do anything beyond answering a well-defined question. And if they were to run multiple parallel subagents, they might give conflicting responses, resulting in the reliability issues we saw with our earlier examples of agents. The benefit of having a subagent in this case is that all the subagent's investigative work does not need to remain in the history of the main agent, allowing for longer traces before running out of context. The designers of Claude Code took a purposefully simple approach.

> *Edit Apply Models*
> In 2024, many models were really bad at editing code. A common practice among coding agents, IDEs, app builders, etc. (including Devin) was to use an "edit apply model." The key idea was that it was actually more reliable to get a small model to rewrite your entire file, given a markdown explanation of the changes you wanted, than to get a large model to output a properly formatted diff. So, builders had the large models output markdown explanations of code edits and then fed these markdown explanations to small models to actually rewrite the files. However, these systems would still be very faulty. Often times, for example, the small model would misinterpret the instructions of the large model and make an incorrect edit due to the most slight ambiguities in the instructions. Today, the edit decision-making and applying are more often done by a single model in one action.

> **Multi-Agents**
>
> If we really want to get parallelism out of our system, you might think to let the decision makers "talk" to each other and work things out.
>
> This is what us humans do when we disagree (in an ideal world). If Engineer A's code causes a merge conflict with Engineer B, the correct protocol is to talk out the differences and reach a consensus. However, agents today are not quite able to engage in this style of long-context proactive discourse with much more reliability than you would get with a single agent. Humans are quite efficient at communicating our most important knowledge to one another, but this efficiency takes nontrivial intelligence.

> Since not long after the launch of ChatGPT, people have been exploring the idea of multiple agents interacting with one another to achieve goals [3][4]. While I'm optimistic about the long-term possibilities of agents collaborating with one another, it is evident that in 2025, running multiple agents in collaboration only results in fragile systems. The decision-making ends up being too dispersed and context isn't able to be shared thoroughly enough between the agents. At the moment, I don't see anyone putting a dedicated effort to solving this difficult cross-agent context-passing problem. I personally think it will come for free as we make our single-threaded agents even better at communicating with humans. When this day comes, it will unlock much greater amounts of parallelism and efficiency.

> **Toward a More General Theory**
>
> These observations on context engineering are just the start to what we might someday consider the standard principles of building agents. And there are many more challenges and techniques not discussed here. At Cognition, agent building is a key frontier we think about. We build our internal tools and frameworks around these principles we repeatedly find ourselves relearning as a way to enforce these ideas. But our theories are likely not perfect, and we expect things to change as the field advances, so some flexibility and humility is required as well.
