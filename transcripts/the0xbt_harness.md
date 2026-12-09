# Building harnesses for multi-agent systems — Gagan Bhat (Anthropic), clipped by @the0xbt

- Source: https://x.com/the0xbt/status/2096361939970474445 — "building harnesses for multi-agent systems"
- Clip author: @the0xbt (caption recap; not the speaker)
- Speaker: Gagan Bhat — product engineer / Member of Technical Staff, Anthropic Applied AI (lower-third: `gan Bhat` · `Member of Technical Staff | ANTHROPIC`)
- Venue: AWS Builder Loft (on-stage cube). Lightning talk; he skipped the live workshop.
- Related repo he names: https://github.com/anthropics/cwc-workshops (`ship-your-first-managed-agent` — SRE agent)
- Local video: `C:\Users\jpana\AppData\Local\Temp\the0xbt_harness.mp4` (12:01.07, 1926×1080, h264 + aac)
- Local audio: `C:\Users\jpana\AppData\Local\Temp\the0xbt_harness.wav` (721.1s)
- ASR: faster-whisper `small`, device=`cpu`, compute_type=`int8`, language=`en` (prob=1.000), vad_filter=true, beam_size=5, word_timestamps=true
- Transcribed: 2026-09-05
- Evidence rule: transcript body is ASR-only. No wording was invented or "cleaned." Burned-in captions and picture-in-picture slides are used in LEARN only, to resolve ASR collisions and recover on-screen architecture. They do not rewrite the body.

@the0xbt's caption framed five steps (not spoken as a numbered list in the talk):

1. Start with the Claude Agent SDK. The harness handles loops, context, and sandboxing.
2. Separate the brain from the hands. Reasoning in one place, tools in a sandbox, 60% faster to first token.
3. Run it server-side and log every step. Close your laptop and it keeps running. Crashes resume from the log.
4. Make failure cheap. Retry dead sandboxes and replay lost context instead of starting over.
5. Turn yesterday's logs into new memory and skills. The harness wakes up smarter. Anthropic calls this "Dreaming".

The 60% / retry-sandbox wording is the tweet overlay. This 12-minute cut does not speak those two phrases. What Gagan actually said is below.

---

## Transcript

[0.0s] I'm a product engineer at Anthropic.
[1.9s] I work on a wide variety of things from improving our models with specific tasks,
[5.7s] to building Asian harnesses,
[7.3s] to working with some of our biggest customers to actually implement Asian use cases,
[12.0s] as well as a wide variety of other things.
[13.9s] It's really my day at the mixed bag.
[16.7s] Today, I'm here to talk about how we've seen the evolution of
[21.7s] agentic surfaces, specifically Asian building interfaces that folks are
[26.2s] acclimated to and how that evolved over time,
[29.0s] and how it's culminated in what we've built recently called Cloud Managed Agents.
[34.0s] It is a product, but I just want to talk more about evolution and
[37.8s] then various use cases and things like that.
[41.3s] Excited to share more.
[43.9s] We'll cover core concepts like how managed agents works.
[47.6s] There is a portion of this that's like a hands-on workshop,
[50.2s] but we're not going to do a hands-on workshop today.
[51.9s] I don't think we have enough time,
[53.2s] so I'll just cover how that would work.
[54.9s] Then we'll talk about it beyond the basics and
[56.6s] what we can get started with later on.
[59.7s] So to start off with, I know all of you are used to building agents before.
[64.2s] And at the beginning of the sunrise of Flourish language models and AI,
[69.9s] we had this offering called the Messages API.
[72.2s] And I'm sure a lot of folks are here familiar with it.
[74.9s] And what we provided was just tokens in and tokens out, right?
[79.4s] So this is just Cloud, you give it the input, and
[82.7s] then you get the next token predictions.
[84.7s] That was Messages API.
[86.7s] And as things became more complicated and
[89.9s] you had to build more complicated agents and loops and workflows,
[95.5s] there was still a need for you to manage and
[98.1s] build your own agentic loop, manage your context, do tool execution,
[103.1s] session state and recovery, handling auth, observability, custom tool logic.
[108.2s] All of this was still yours to build.
[111.0s] And so there was still a problem in managing all of these.
[114.4s] We then saw the rise of Cloud code, which is our take on an agentic harness.
[119.5s] And we wrapped that into something called the Cloud Asian SDK.
[123.2s] And this Asian SDK essentially provided that agentic loop and harness.
[127.2s] It provided context management.
[129.1s] It provided built-in tool executions of the sandbox and
[132.1s] a file system capability.
[134.1s] And under the hood, it still uses Messages API for tokens in and tokens out,
[138.4s] right?
[138.6s] But you still had to manage hosting and scaling, session state,
[143.3s] observability, custom tool logic, etc.
[146.3s] There was still a lot of work that you had to do to take your agent to production.
[150.9s] The third iteration, and this is kind of the evolution of agentic services,
[155.3s] is what we call Cloud Managed Agents.
[157.9s] And the idea is that you come with just your task and
[161.7s] your agent configuration, and you come with any of your custom tool logic.
[166.4s] And Anthropic handles the purpose-built harness, the tool runtime and sandbox,
[172.3s] the session state persistence and checkpointing,
[175.1s] auth, credential walls and storing API keys securely for other services.
[181.5s] And of course, hosting, scaling, observability.
[184.2s] You don't have to worry about that out of the box.
[186.3s] And of course, under the hood, it's tokens in, tokens out.
[190.1s] And this is how we've kind of seen the evolution of what interfaces
[194.1s] developers use to build agents.
[198.0s] And so really, Cloud Managed Agents, something that's fairly new,
[201.7s] is our fastest way to build and ship transformative agentic products.
[205.9s] If you want to go from idea to actually having the highly feature-rich agent
[211.3s] in your product, I would recommend you start with Cloud Managed Agents.
[215.6s] And I'll show you how you can get started pretty quick and
[217.6s] it'll kind of illustrate how quickly you can take stuff to production.
[221.4s] Because oftentimes we found that customers spend a bit of time,
[226.0s] like it takes hours to get to a prototype and then weeks to actually
[230.0s] ship your agent to production because there's so much to handle
[233.3s] around the actual agent product.
[236.3s] So there's three primary resources in Cloud Managed Agents.
[239.6s] First is the persona and capabilities, what your agent is,
[244.1s] which model it uses, the prompts, tools, MCT servers, skills.
[249.1s] All of this is versioned and immutable, so you can iterate on those
[252.7s] and roll back if needed.
[254.9s] The second is infrastructure and guardrails.
[258.1s] What container does your model live in?
[261.0s] How does the networking boundary of that container?
[263.6s] How, what is it defined?
[265.3s] And what are the allowed hosts?
[267.4s] What is not allowed?
[268.7s] Things like that.
[269.4s] Things, the environment that your agent lives in,
[272.0s] that's the second resource we expose.
[274.3s] And third is the actual sessions resource,
[276.8s] which is you take your agent configuration
[279.8s] and then you take the environment that you configured
[282.5s] and then you spin up your session, right?
[285.0s] So three simple resources.
[286.3s] There's a few more like richer API things
[289.9s] that I can talk about later, but these are the core things
[292.3s] that you can use to configure and ship your agent
[296.3s] in blazing fast time.
[298.7s] And as a reminder, with Cloud Managed Agents,
[301.8s] the agentic loop is running server side.
[305.4s] What this means is that the orchestration
[308.3s] and execution of the agent is happening in the cloud.
[312.8s] And what you're doing is essentially handling
[316.3s] and directing that agentic loop in the cloud.
[319.3s] So your events go in and you push the agent
[322.7s] in different directions as needed.
[324.8s] The actual, and you can close your laptop
[326.4s] and the agent is still running in the cloud.
[328.3s] That's the analogy.
[330.3s] And a key architectural change has occurred,
[333.5s] which is previously the agent loop
[337.4s] and the tool execution used to happen
[339.5s] in the same container as where the agent was hosted.
[343.2s] This meant that every single time
[344.9s] you had to start an agent, there was a high latency cost
[347.7s] and there was a single point of failure.
[349.4s] If the container went down, then your agentic loop goes down.
[352.2s] With Cloud Managed Agents, the agent loop
[354.2s] is separated from the actual sandbox.
[359.0s] So the brain model is separated from the hands,
[363.1s] from the tools, from the sandbox,
[365.3s] because not every agent use case needs a sandbox
[367.9s] and it can only be spun up when needed.
[371.1s] And this is a critical architecture difference
[372.9s] because it allows you to scale,
[374.7s] allows us to scale way more quickly
[377.9s] and for you to have much lower latency
[379.6s] and higher reliability.
[382.0s] So there's a hands-on workshop,
[383.9s] but we won't have time again to get into this
[385.6s] because of the lightning talk.
[386.8s] I gave this talk at Code with Cloud,
[388.8s] which is our developer conference,
[390.7s] and you can check it out.
[392.0s] There's an open source repo, GitHub,
[394.1s] Anthropik, or Anthropik organization,
[396.4s] and CWC workshops.
[398.1s] There's a folder in there that shows
[400.4s] how you can ship your first managed agent.
[402.5s] It's like an SRE agent.
[404.0s] And I'll walk through that right now.
[405.6s] So let's say you have an incident
[408.1s] and your checkout service is more than high baseline
[412.6s] and wouldn't have been nice
[414.2s] if there was like an SRE agent
[415.9s] with a full, rich set of capabilities
[417.5s] that can investigate and find what's going on.
[420.4s] Well, in this workshop,
[422.4s] we kind of walked through how to implement that
[424.1s] and it's quite simple.
[425.7s] So as I said before,
[427.0s] first you define what your agent is.
[429.6s] So you write this piece like a small piece of code,
[432.4s] of course, we'll write it for you,
[434.4s] but you write this piece of code
[436.1s] that kind of describes the tools that the agent has,
[438.9s] the model you would use and the name of it
[441.2s] and immediately when you use it,
[443.2s] it's persisted in the cloud.
[445.5s] And then you define where your container is.
[448.8s] So you will define the networking boundaries,
[453.1s] like how much internet access the model has,
[455.2s] things like that.
[456.0s] And you persist that in the cloud,
[457.6s] you get a unique ID.
[459.5s] And then you use,
[460.7s] and then you mount any data you want.
[462.5s] So if you want to upload a log file
[464.1s] for the agent to use when investigating stuff,
[466.6s] you can upload that.
[467.8s] If you wanna upload any skills,
[469.6s] you can do that
[470.5s] and all of this is persistent in the cloud.
[473.4s] And then you use the agent and environment
[476.1s] that I talked about
[477.3s] and you start the session, right?
[479.0s] You use the agent ID environment
[481.1s] and start the session.
[482.4s] And this agent in the cloud
[484.3s] will have a real sandbox that it can use
[486.8s] to do the same grab,
[489.4s] glob capabilities to use
[492.4s] and find the root cause of the issue you're experiencing.
[496.9s] And all of this,
[498.2s] as you're writing this code,
[499.6s] this is production grade.
[501.5s] So when you're happy with your agent,
[503.4s] you can use that same agent ID,
[505.8s] same environment,
[507.0s] and then you can put this into your product
[509.5s] and ship it as a real agent on your platform.
[512.9s] The scalability comes built in.
[514.7s] So when you're ready with your agent prototype,
[516.6s] you can serve it to your users
[518.1s] with minimal changes needed.
[520.2s] And as a reminder, sessions speak in events.
[522.9s] And some of this, of course,
[525.1s] these things may change.
[526.9s] So just double check
[528.2s] when you're using the Managed to API.
[530.2s] But the idea is from the cloud,
[532.7s] you will get events about what the agent is doing
[535.1s] and you would send events back to control
[537.2s] and see what that control
[539.3s] and move its direction.
[540.9s] So just to illustrate this,
[543.1s] the cloud agent is actually running in the cloud
[546.1s] and you would get any custom tool use
[548.6s] if there's any local needs
[550.0s] or if it's just the MCP server will directly reach out.
[553.1s] And you can kind of handle and orchestrate the agent
[555.7s] from your product.
[557.1s] You don't have to worry about actually posting the agent,
[559.9s] et cetera.
[560.8s] All you have to worry about
[561.8s] is providing it the right context
[563.9s] and providing it the right task when needed.
[567.9s] And this is just a snippet of code
[569.7s] that opens the streams and sends the messages
[572.3s] and this is not necessarily relevant.
[575.1s] And as a reminder,
[576.4s] the conversation lives in the cloud.
[579.0s] And some of this code,
[580.0s] it's no longer in beta, so ignore this.
[581.9s] But the conversation lives in the cloud,
[584.4s] so the sessions are essentially persisted.
[589.3s] So you can create multi-session persistence
[594.5s] and you can list out all the sessions you have in the cloud
[597.0s] with a simple command.
[598.5s] No need to worry about how to persist a transcript,
[601.0s] store it, read from it, et cetera.
[604.0s] And there's way more features.
[605.8s] There's sub agents or multi agents
[608.1s] where you can spin off agents in a hierarchy memory
[613.5s] so you can learn from your sessions
[615.4s] and remember things over time
[617.5s] and your agent gets better.
[619.5s] There's dreaming, which is not mentioned here,
[621.4s] that learns from transcripts over time
[626.4s] and implements skills
[627.6s] and improves the memory store to perform better in the future.
[632.0s] Outcomes, which iterates on a product multiple times,
[636.1s] kind of like a Ralph, I can move.
[637.1s] But it iterates on it to give a high-quality output.
[640.7s] Waltz, which is super important
[642.1s] because it allows you to store your credentials
[644.2s] in a highly safe manner.
[646.0s] MCT servers, web hooks, permission policies, interrupts.
[651.5s] There's also even a console agent builder
[653.5s] where you can go into the entropic console
[655.5s] and describe in plain text what agent you want
[657.8s] and you get a production-grade configuration
[659.7s] that you can use in your product.
[661.2s] And there's also scheduled and triggered agents.
[663.3s] Let's say you want your agent
[664.5s] to run automatically regularly at 1 a.m. every day.
[668.6s] You want a daily digest every morning at 8 a.m.
[671.2s] And you want that for your users
[673.5s] that are scheduled and triggered,
[675.0s] which allows you to set up your agents
[676.3s] like a cron job that runs at a scheduled manner.
[681.2s] And so with that today,
[682.8s] we were able to hopefully get the mental model
[684.3s] of managed agents, the evolution of leadership
[687.1s] of a working agent quite yet,
[688.8s] but you can do that with the link provided.
[691.1s] And then you also know where to go next.
[692.7s] There's way more features.
[693.6s] It's highly feature-rich.
[695.4s] And if you have any questions,
[696.5s] like feel free to just email me or LinkedIn me.
[699.5s] I should go ahead and drop back
[700.6s] and then we can go ahead and take a look
[702.6s] at any feature requests as well.
[705.7s] So with that, I'm excited for everyone to get started
[709.4s] and looking forward to speaking with folks here.
[712.1s] So thanks for taking the time.

---

## LEARN

Gagan Bhat (Anthropic Applied AI) at AWS Builder Loft. The clip is a 12-minute lightning pass of Claude Managed Agents. He did not run the workshop live. The architecture he actually walked is three surfaces, then three resources, then brain/hands, then a verbal walk of the SRE workshop, then a "beyond the basics" list that includes Dreaming.

@the0xbt packaged that as five steps. Use those as the index. Fill them from this talk, not from the longer AI Engineer session unless noted.

### ASR collisions (do not treat as extra terms)

| ASR | Resolve to | Evidence |
|---|---|---|
| `Asian harnesses` / `Asian building interfaces` / `Cloud Asian SDK` / `Asian SDK` | **agent** harnesses / **agent-building** interfaces / **Claude Agent SDK** | PiP slide 02 title: "Claude Agent SDK". Caption stream is word-by-word ("MODELS", "WANT", "WAS"…). |
| `Cloud` (model), `Cloud code`, `Cloud Managed Agents`, `cloud agent` | **Claude** / **Claude Code** / **Claude Managed Agents** | Lower-third ANTHROPIC; PiP slides 01–03. |
| `Flourish language models` | **frontier** language models | Spoken around Messages API origin. |
| `credential walls` / `Waltz` | **vaults** | Same sentence: "store your credentials in a highly safe manner." |
| `MCT servers` | **MCP** servers | He later says "MCP server will directly reach out" at 550s. |
| `Anthropik` / `CWC workshops` | **anthropics/cwc-workshops** | Spoken "GitHub … Anthropic organization … CWC workshops." |
| `Code with Cloud` | **Code with Claude** | Developer conference name. |
| `grab, glob` | **grep**, glob | Sandbox file tools. |
| `more than high baseline` | checkout latency **10× over baseline** | Incident setup; longer talk uses P99 10×. |
| `posting the agent` | **hosting** the agent | "you don't have to worry about actually hosting." |
| `Ralph, I can move` | **Ralph Wiggum** (iteration loop) | Outcomes = iterate until quality. |
| `entropic console` | **Anthropic console** | Console agent builder. |
| `Managed to API` | **Managed Agents API** | |
| `day at the mixed bag` | **day-to-day is a mixed bag** | |

### The three surfaces (what he actually drew)

PiP overlays, not ASR. Pink = run by Anthropic. White = yours to build and run.

**01 Messages API** — "The model is provided. Everything around it is yours to build."

```
Your product (AI feature)
    → Agentic loop  (calls Claude, runs tools, manages context)
         ⇄ Claude Messages API
Production (all yours): Session management · Observability · Credentials · Hosting infrastructure · Sandboxing
```

Spoken: tokens in, tokens out. You still own the loop, context, tool execution, session state and recovery, auth, observability, custom tool logic.

**02 Claude Agent SDK** — "The agentic harness is provided." One box, on **your** infrastructure.

```
Your product embeds the SDK
    → Sandbox { Agentic loop | Filesystem | Tools }
         ⇄ Claude Messages API
Production: Session management, Observability = Anthropic primitives, yours to build on
            Credentials, Hosting infrastructure = still yours
```

Spoken: packaged Claude Code's harness — built-in agentic loop, context management, sandbox tool execution, filesystem. Still Messages API under the hood. Still your job: hosting, scaling, session state, observability, custom tools.

**03 Claude Managed Agents** — "You own the product. Agents are production ready."

```
Your product calls Managed Agents APIs
    The brain:  Agentic loop (caching, compaction, and tools built in) ⇄ Claude Messages API
    The hands — spun up on demand:
        Sandbox (secure container with persistent filesystem)
        Credentials (auth and secrets managed)
Production (Anthropic): Session management · Observability · Hosting infrastructure
Yours: task, context, domain / custom tool logic
```

Spoken: you bring task + agent config + custom tool logic. Anthropic runs purpose-built harness, tool runtime/sandbox, session persistence and checkpointing, auth/credential vaults, hosting, scaling, observability. Prototype in hours, production used to take weeks.

That is the whole evolution. SDK is step 1 of the tweet. Managed Agents is steps 2–5 sitting on top of it.

### Three primary resources (the config model)

Spoken at 236–285s. Versioned, immutable, rollback-able on the agent object.

| Resource | He called it | What you set | Persistence |
|---|---|---|---|
| **Agent** | "persona and capabilities, what your agent is" | model, prompts, tools, MCP servers, skills | versioned + immutable; iterate and roll back |
| **Environment** | "infrastructure and guardrails" | which container, networking boundary, allowed / denied hosts | persisted; unique ID |
| **Session** | "you take your agent configuration and the environment and spin up your session" | agent ID + environment ID (+ mounted files/skills) | durable cloud record; listable |

He said there are richer API objects later. These three are the ones you use to ship.

### Step 1 — Claude Agent SDK harness (loops, context, sandbox)

SDK = Claude Code's harness, embeddable. It already does:

- the agentic loop
- context management
- sandbox tool execution
- filesystem

It does **not** do production: hosting/scaling, durable session state, observability you can operate, credentials, custom tool logic at product scale.

House implication: a "harness" here is not a prompt. It is loop + context + sandbox + (later) session log. If we only have a system prompt, we do not have a harness.

### Step 2 — Brain / hands separation

Spoken 330–380s. On-screen: "The brain" vs "The hands — spun up on demand."

**Coupled (old):** agent loop and tool execution in the **same container**. Cost:

- high latency every start (container must be up before reasoning starts)
- single point of failure — container dies, the loop dies

**Decoupled (CMA):**

- **Brain** = agentic loop + Claude + caching/compaction/tools-in-loop
- **Hands** = sandbox + credential vault, created **only when needed**
- "not every agent use case needs a sandbox"

Effects he claimed **in this clip**: scale faster, **lower latency**, **higher reliability**. He did **not** say "60% faster to first token" here. That number is the tweet (and the longer AI Engineer talk: ~60% P50 / >90% P95 TTFT after decoupling). Do not treat 60% as spoken in this video.

Credentials: vaults decrypt at tool-execution runtime so the model never sees tokens. ASR `walls`/`Waltz` = vaults.

### Step 3 — Server-side loop + log

Spoken 298–328s and 520–603s.

- Orchestration and execution run **in the cloud**. Your product sends events in, steers the loop, receives events out.
- **"you can close your laptop and the agent is still running in the cloud. That's the analogy."**
- **Sessions speak in events.** Cloud → events about what the agent is doing. You → events back to control / change direction.
- Custom tools can run locally if needed; MCP can be reached directly.
- **Conversation lives in the cloud.** Sessions persisted. Multi-session persistence. List sessions with a simple command.
- "No need to worry about how to persist a transcript, store it, read from it."
- Session state persistence **and checkpointing** is in the Anthropic-handled pile (172s).
- Code he gestured at: a snippet that **opens the streams and sends the messages**. He said some of the on-screen code is stale ("no longer in beta, so ignore this") — API may have moved; double-check the Managed Agents API.

He did not, in this cut, walk a crash-resume demo. Persistence + checkpointing + "conversation lives in the cloud" is the log. Resume-from-log is implied by that durable session, and is explicit in the tweet / longer talk.

### Step 4 — Cheap failure / replay

In **this** 12-minute cut he argues cheap failure via architecture, not via a retry API walkthrough:

- Same-container design = SPOF. Split brain/hands so a dead sandbox is not a dead brain.
- Sandbox is on-demand — retry is "spin another one."
- Durable session + checkpointing + listable transcripts = you do not restart from a blank context.
- Prototype ID == production ID: same `agent_id` + same environment, ship with "minimal changes." Failure of the prototype path is not a rewrite.

What the tweet adds that this clip does **not** say out loud: "retry dead sandboxes and replay lost context instead of starting over." That is the Isabella section of the longer talk (session states `idle` / `running` / `rescheduling` / `terminated`; harness rereads slices from the session log after Claude discards them). Treat it as the same product, not as a quote from this video.

### Step 5 — Dreaming = logs → memory / skills

Spoken 604–627s, almost as an aside ("which is not mentioned here"):

> There's dreaming … that learns from transcripts over time and implements skills and improves the memory store to perform better in the future.

Inputs he named: **transcripts** (the session log from step 3). Outputs: **skills** + **memory store**. Not weight updates. The next day's sessions start from a better memory.

He bundled it with:

- **Subagents / multi-agents** — spin off agents in a hierarchy; **memory** so the agent learns from sessions over time
- **Outcomes** — iterate on a product multiple times, "kind of like a Ralph Wiggum," until high-quality output
- **Vaults** — credentials stored safely
- **MCP servers, webhooks, permission policies, interrupts**
- **Console agent builder** — describe the agent in plain text in Anthropic console → production-grade config
- **Scheduled and triggered agents** — "like a cron job": 1 a.m. regular run, 8 a.m. daily digest for users

Dreaming is the overnight compaction of yesterday's traces into durable memory/skills. Outcomes is the in-run grader loop. They are not the same.

### Workshop he walked (code / config he showed)

He pointed at `github.com/anthropics/cwc-workshops` → folder **ship your first managed agent** → **SRE agent**. Room camera caught numbered workshop slides with code blocks; the PiP overlays for 01–03 are the only diagrams sharp enough to transcribe. Verbal sequence:

1. **Define the agent** (small code): tools, model, name → persisted in the cloud.
2. **Define the environment / container**: networking boundaries, how much internet the model has → persist, get a **unique ID**.
3. **Mount data**: upload a log file for investigation; upload skills. Persistent in the cloud.
4. **Start the session**: `agent ID` + `environment` → session. Cloud sandbox with **grep / glob** to find root cause of checkout incident.
5. Same `agent_id` + environment goes into the product. Scalability built in.
6. **Sessions speak in events.** Stream open + send messages (snippet on screen; he said ignore beta-era bits).
7. List sessions in the cloud. Transcript persistence is not your problem.

Scenario: checkout service incident, latency "more than high baseline," SRE agent greps logs in a real sandbox and returns root cause. He said the workshop code **is already production-grade** — no second rewrite to ship.

He did not dictate function names in this clip. The named folder's seven calls (for house mapping, not as spoken): `skills.create` + `agents.create`, `environments.create`, `files.upload`, `sessions.create`, `sessions.events.stream` + `.send`, local tool handler, `sessions.delete`. Toolset type in that workshop: `agent_toolset_20260401`. Log mount path in the workshop prompt: `/mnt/session/uploads/app.log`. Do not pretend he read those identifiers aloud.

### What he told the room to do next

- Mental model of Managed Agents today; working agent via the repo link.
- Email / LinkedIn him; feature requests welcome.
- Start with Managed Agents if the goal is idea → feature-rich agent in a product.

He did not claim you must rebuild this by hand. The tweet's closer ("most people spend weeks building this by hand, you don't have to") is @the0xbt, matching Gagan's hours-to-prototype / weeks-to-production line.

---

## HOUSE MAPPING

How each of Gagan's steps maps onto **this house**: Hermes profiles + gateway, Grok swarm agents, mission-control :3007, bot-improver dreaming loop, MemCore.

| Gagan step | House piece | What we already have | Gap |
|---|---|---|---|
| **1. SDK harness** (loop + context + sandbox) | **Hermes profiles + gateway** | Each profile is a harness: `SOUL.md`, skills, `conversation_loop` / turn loop, `sandboxes/`, `sessions/`, `state.db`, compaction. Gateway is the always-on runtime (Telegram etc.), profile routing, session keys. 17 profiles (Leo, Cynthia, Eve, …). | Grok swarm is a **thinner** harness: `~/.grok/agents/*.md` + tools + `spawn_subagent`. No per-worker sandbox, no Claude-Code-class compaction. Swarm is closer to "Messages API + a loop we didn't write." |
| **2. Brain / hands** | Hermes turn loop vs `tool_executor` + `sandboxes/` vs **Grok swarm workers as hands** | Hermes: reasoning in the profile process; tools/MCP/sandbox are the hands. Grok swarm: Leo/Jeremy = brain; coder/scout/qa/builder/watcher/… = specialist hands with isolated prompts. | **Not decoupled like CMA.** Hermes brain and tools usually share the profile process — a stuck tool can stall the loop. Grok hands run on the same Windows host as the brain (Read/Write/Shell), no on-demand sandbox, no credential vault at tool-runtime. Swarm isolation is prompt/role, not container. |
| **3. Server-side + log every step** | **Hermes gateway** (close-laptop) + **mission-control :3007** (the registry / run inspector) | Gateway already matches "close your laptop, it keeps running": cron, Telegram, session persistence, `session_recovery`, trajectory/logs per profile (`logs/`, `sessions/`). Cron is the scheduled/triggered agent he described (1 a.m. / 8 a.m. digest). | **mission-control :3007** is named in `00-Shared/SHARED_MEMORY_CORE.md` as the agent registry. NYK audit: still a **BIG GAP** — we manage ~52 cron jobs blind via `cronjob list`, no dispatch / run-failure / spend UI. Upstream MC default is `:3000`; house plan is `:3007`. Grok swarm traces die with the chat unless someone writes a vault note. We do **not** have CMA-style "sessions speak in events" as a product API. |
| **4. Cheap failure / replay** | Hermes checkpoints + cron reschedule + **bot-improver failure triage** + MC run review | L7 checkpoints enabled. `session_recovery` rebuilds routing from `state.db`. Bot-improver scans `last_status=error` crons, classifies (delivery / tool / loop / infra), one prompt-fix per run. Grok worktrees isolate edits. | No first-class **session log replay into the live context window**. If Claude/Hermes compact away a slice, we cannot reread it from a durable session resource the way CMA does. Dead Hermes sandbox ≠ auto-spawn replacement. Grok swarm failure = the parent reports it; there is no `rescheduling` session state. MC would be the place to inspect failed runs **if it were up**. |
| **5. Dreaming** (transcripts → memory + skills) | **bot-improver** + Hermes `/learn` + per-profile `memories/MEMORY.md` + **MemCore** | Bot-improver **is** our dreaming loop: daily cron, review one bot's last outputs, one concrete fix (skill / memory / file), log `JOURNAL.md`. Hermes `/learn` authors a skill from a session. Profile `MEMORY.md` is the local memory store. Vault `transcripts/` (this file) is skill-fodder. | **Not automatic and not fleet-wide.** Dreaming in CMA is a scheduled batch over **all** session transcripts into a shared memory store. Bot-improver is one-fix-per-run, human-shaped, not "read every log." **MemCore** (`00-Shared/SHARED_MEMORY_CORE.md`, target `MEMCORE.md`) is the house shared core — write-back of durable facts/corrections is still the named gap. Seats do not yet append `[CORRECTION]` / dated facts as a matter of course. No transcript→skill compiler on a timer except whatever `/learn` a human/Leo invokes. |

### Resource-for-resource

| CMA resource | House equivalent |
|---|---|
| Agent (model, prompt, tools, MCP, skills — versioned) | Hermes profile: `SOUL.md` + `config.yaml` + `skills/` + MCP. Grok: `~/.grok/agents/<role>.md`. **Not immutable/versioned** the way CMA agents are — we edit files in place; git is the rollback. |
| Environment (container, network allowlist) | Hermes `sandboxes/` + tool guardrails. Grok: the Windows user session. **No allowlisted hosts per agent.** |
| Session (durable cloud record, events, list) | Hermes `sessions/` + `state.db` + gateway session keys. Grok: the current conversation. **mission-control :3007** is supposed to be the cross-runtime session/run list. |
| Vaults | Hermes secret sources / profile `auth.json`. Not a decrypt-at-tool-runtime vault; models can still see env if a tool dumps it. |
| Outcomes (grader loop / Ralph) | qa swarm worker + charter "no Done without evidence." Not a rubric agent with iteration budget. |
| Scheduled / triggered | Hermes cron (the fleet). Bot-improver is one of those crons. |
| Dreaming | bot-improver + `/learn` + MemCore write-back (planned). |
| Console agent builder (plain text → config) | We do not have this. Closest: Leo dispatch + a Grok coder writing a profile/skill. |

### What to steal, in house language

1. **Keep treating Hermes profiles as the Agent SDK.** Do not rebuild the loop. Invest in the parts CMA absorbed: durable session logs, sandbox on demand, credential isolation.
2. **Name the Grok swarm as hands, not as a second brain.** Parent (Leo / this session) owns the loop; workers get one job and one artifact. That is Gagan's hierarchy, minus the cloud session object.
3. **Stand up mission-control on :3007** so "sessions speak in events" has a UI: dispatch, inspect runs, review failures, spend. Until then the fleet is server-side but blind.
4. **Wire bot-improver to real traces, not just cron status.** Dreaming needs yesterday's **transcripts** (Hermes session logs + Grok session notes + this `transcripts/` shelf) written into `MEMORY.md` / skills / **MemCore**. One-fix-per-run can stay; the input has to be the log.
5. **MemCore is the memory store Dreaming writes to.** Until seats write dated facts and `[CORRECTION]`s, we have a vault and no organizational memory. Gagan's "agent gets better overnight" does not happen because we file notes in 17 profile memories that never merge.

### Do not invent from this video

- He did not say 60% TTFT in this cut.
- He did not demo crash-resume or name session states `idle/running/rescheduling/terminated`.
- He did not show the seven Python function names on a readable overlay.
- He did not talk about Hermes, Grok, or our stack. Mapping above is ours.
