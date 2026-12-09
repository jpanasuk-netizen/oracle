# Claude Code SDK + GitHub Action — Sid Bidasaria (Code with Claude)

- Speaker: Sid Bidasaria, engineer on the Claude Code team (Anthropic)
- Event: Code with Claude (San Francisco); GitHub Action announced the same day
- Source audio: `C:\Users\jpana\AppData\Local\Temp\claude_code_workflow.wav`
- Duration: 20:50 (1250.8s)
- Transcription: faster-whisper `small`, English, CPU int8 (2026-09-06)
- ASR notes: lightly cleaned for obvious errors (GitHub / Claude / flag names / speaker name). Filler and live-demo asides kept. Exact flag spelling is as spoken on stage (`--allowedTools`, `--output-format`, `--system-prompt`, `--permission-prompt-tool`).

---

## [00:00] Intro and agenda

My name is Sid Bidasaria. I am an engineer on the Claude Code team, and today we're going to be talking a little bit about the Claude Code SDK and the Claude GitHub Action that was just announced today.

A little bit about the agenda. We do a little quick start for the SDK, just to give some examples of how to get started and how to use the SDK. We will then dive into a live demo of the GitHub Action, which should be fun. The GitHub Action was built on top of the SDK, so it's meant to be a source of inspiration for the kind of things that you can do using the Claude Code SDK.

We'll then dive into some more advanced features of the SDK, and then we'll end with having all of you set up the Claude GitHub Action on your repo so you guys can start using it and build on top of it.

## [00:56] Audience check

Before we get started, can I get a show of hands here? How many people have used Claude Code? Okay, it's a lot of people. And of the people who have used Claude Code, how many have used `claude -p`, or know what that is? Okay, okay, far fewer people. It's good to know.

If you guys don't have Claude Code installed on a laptop, that's how you get it. I'd encourage you to install it on laptops and follow along. There will be parts of this talk that will be beneficial to follow along, and then if you don't want to, you don't have to. It's all good.

## [01:33] What is the Claude Code SDK?

What is the Claude Code SDK? It is a way to programmatically access the power of the Claude Code agent in headless mode. This is powerful because it's a new kind of primitive and a new kind of building block that allows you to build applications that just weren't possible before.

Things that you can do with the SDK are like super simple things to get started. For example, you can use it like a UNIX tool. The UNIX-ish tool philosophy is what really makes Claude Code powerful, because you can plug it in anywhere where you can run bash or a terminal. So you can use it in your UNIX pipelines. You can pipe stuff into it, pipe stuff out of it, make complex chains out of there and stuff like that.

You can then build CI automation on it, so you can have Claude review your code. Some people actually get Claude to write new linters for them too. So Claude can lint your code if there's specific things that you can't define programmatically — you can get Claude Code to do it.

And then we get into fancier applications as well. If you want to build your own chatbot that's powered by Claude Code, that's certainly possible. If you want Claude Code to write you code in a new environment or a separate remote environment, you can build those kinds of applications as well.

There are a few features — we'll talk more about the features in the coming slides. And we have Python and TypeScript SDKs, or like bindings for the Claude Code SDK, coming up soon. So that should make it much easier for you guys to consume it and build on top of it.

## [03:03] Basic examples: `claude -p`

Let's jump into some basic examples. Calling the Claude Code SDK is as simple as doing `claude -p` and following it up with the string that you want to ask Claude. So in this example, I'm telling Claude to write me a Fibonacci sequence generator. And if you notice I also give it a `--allowedTools` right, which is a way for me to proactively give it access to the right tool so it can write files to my file system.

And then this is something I like doing too: piping logs to Claude. So you can do `cat app.log` and then pipe that into `claude -p`. I don't like looking at logs manually, so this is something I do quite often. And as you can see it does a pretty decent job of summarizing what the log failures were.

Similarly, if you're anything like me, I just can't get myself to understand the output of `ifconfig`. I still don't know what it means, but Claude does, and Claude does it for me over here.

And finally, this is kind of what makes the SDK tick: we have an output format. If you do `--output-format json`, Claude Code will actually output things — or its response — in JSON as opposed to plain text, and you can parse this JSON and build on top of it. We'll talk more about details for what else you can do with this JSON, but I wanted to throw that example out there.

## [04:33] GitHub Action live demo (quiz app)

Let's get into a significantly more complex example now, which is the Claude GitHub Action. The Claude GitHub Action was built on top of the SDK, and it can be used to review code, it can be used to create new features, it can be used to triage bugs, and so on. And this is also open source. I'll include a link at the very end of the talk so you guys can go have a look at the source for inspiration for how to use it. But for now let's jump into a live demo on my laptop.

I have cloned a popular small open-source quiz app for the purposes of this demo, and we are going to fire it up just to see how that works, and then we will talk about building something on top of it for us.

So I just did an `npm start` which opened up my shiny new quiz app. It's actually pretty nifty. It allows you to choose a bunch of categories, how many questions you want, difficulty — definitely easy for me, I suck at trivia — type of questions, and then there's a countdown timer. So we're not going to actually answer these unless someone feels very strongly, please shout out the answer. But I'm just going to fly through these just to show you guys how this little quiz app works.

There we go. Not surprising, I got a great F, but that's okay.

This was the little demo quiz app that's open-sourced, and if we look at the issues for this repo we see a couple very interesting ones. There's one issue that says we should add power-ups for 50/50 elimination of options and skip questions for free. Because I suck at trivia, I really like that feature and I want to build it.

And before this presentation, I already installed the Claude GitHub Action on my repo, so it's already available, but we'll go over how to set that up later too.

Okay, so here's the issue. It has pretty sparse details on how to implement this. It's just literally a feature, a wishlist really, like a wish feature. It's saying: add a power-up option in the config; 50/50 elimination; for the skip question it should award user points even though the question was skipped; and users should be able to configure this from the config page. So there's a lot of creative room for Claude to do whatever it wants to do in this case, and I'm excited to see what it actually ends up building.

So what I'm going to do is say `@claude please implement this feature` and comment on it. It usually does take four or five seconds for it to respond. And while it's doing that, for good measure, we'll just also take this other GitHub issue. This is talking about a per-question timer. So we saw there was a global timer on the quiz app, but there was no per-question timer. So that's what this one's talking about. So let's go and say `@claude please build this`. And now we have two things building.

Cool. So now when I get back to this tab, you see that Claude responded with a comment on this GitHub issue saying that it's working. It also has a link to the job run, which is the GitHub Action run. If I click into it and if I actually click on the logs, I'll see that it's doing a bunch of stuff. You can see all this JSON being output. This is from the SDK. You don't want to look at the JSON too much because it's not much fun to parse it manually. But over here we can see that it also created a to-do list for us. So Claude is now going to actually go through this to-do list and try to implement the power-up feature. And similarly for the question timer, it's going to do something similar.

One more thing that we should do here: there are already a couple pull requests that have been opened for this repo, and let's get Claude to review it or change some of these pull requests, just for fun. There's this one which is "change background color to blue." All right, I actually think I like green better. So I'm just going to be like, all right Claude, please change this to green. This one is fairly easy and I'm pretty sure Claude's going to do this, but I just wanted to show you guys that it can also add commits for a pull request that's already open.

Okay, so this is going to take a few minutes to run, and while this runs, let's go back to the presentation and then we'll check up on how this is doing towards the end.

## [09:25] SDK deep dive: permissions, output, system prompt

Let's do a little bit of a deep dive on the features of the SDK.

When you call `claude -p`, by default it has no edit or destructive permission access, which is great for safety, but it's not great for actually getting things done. Which is why there is a `--allowedTools` option which allows you to preconfigure Claude with any permissions that you think it might need in the future for your given task.

So in this case, the first example, you see that I've given it Bash permissions to `npm run build`, `npm test`, and the Write tool — which is a good set of permissions, because this allows Claude to self-verify what it's writing, and build your project and test, and then continue writing.

Similarly for MCP, if you have MCP servers configured, you can allow-list those MCP tools as well. So it's a very similar process.

Then, structured output. We already saw an example of structured output both from the GitHub Action's logs and also the little screenshot I showed you earlier. But there's two modes here: there's `stream-json` and `json`. It does exactly what it sounds like. If you select `stream-json`, it'll actually stream messages to you as and when they're available, versus `json` will just give you one giant blob of JSON at the end. And parsing this JSON and building on top of it is really how you can make use of the Claude Code SDK and then create features for your users.

And then you can also configure the system prompt. So you can do `--system-prompt "talk like a pirate"` and you can get Claude Code to talk like a pirate for the rest of your day, which is actually quite fun. If you haven't done it, I'd encourage you to try it out.

## [11:23] Session resume and `--permission-prompt-tool`

We also have a few user-interaction features built into the SDK. And what that means is, the first one is resuming session state. When you call `claude -p` in structured output or JSON mode, it's going to return a session ID. And this session ID is useful because you can then reference the session ID to go back to the same context state that Claude had when it finished that process.

So by preserving these session IDs and keeping track of them, you can enable or build user-interactive features where the user says something, you pass that on to Claude, Claude returns a response, and now you want the user to give feedback on that response. And that's how this kind of enables you to build those types of interactions in your apps.

And then the last one — and this one's actually pretty interesting and it's fairly recent too — it's `--permission-prompt-tool`. We talked a little bit about how to give Claude permissions using the `--allowedTools` flag, and that requires you to preconfigure them in advance. But what if you didn't want to do that, because you don't know what tools Claude would want to use in the future?

In that case you can use the `--permission-prompt-tool` and offload the permission management to an MCP server. So you can ask users in real time for whether they want to accept a tool or reject a tool, and you can have an MCP server kind of handle that for you, as opposed to trying to predict which tools are okay and which tools are not. So this is fairly recent, and we'd love to get feedback on this if you guys end up trying it out.

## [13:06] Demo results: power-ups, PR color change

Okay, let's go back to our demo and see what Claude's done.

All right, so this is the power-up issue. We can see that Claude has actually gone through his to-do list. Okay, I'm going to open a PR. There's a link over here to create a PR, and I'm going to click that and see what that gives us. And I'll actually create the pull request too, so it's easier for us to review.

I don't really know how this codebase works, but we'll still eyeball it just to see if, you know, it's doing the right thing. So you see some set-power-up stuff, seems all right. Okay, there's like some configuration and the main component.

All right, I think what we should do, and what would make this fun, is if we just get this branch locally and see what Claude did, because there's no way that we can actually figure out what it did in the short amount of time that we have. So I'm going to go back to my terminal, do a `git fetch`, check out the branch that Claude just created, and restart our process.

Okay. Awesome, it looks like we have a power-up section now at the bottom of our config page, and it's a little checkbox. I like that touch. We'll keep both of them on, and now let's select general knowledge and start playing this game. Let's see what it did.

Oh, sweet. So you see there has this little 50/50 button on the bottom left and a skip-questions button on the right. I'm just going to [use] 50/50 because I have no idea what the answer this is. Does anybody know what that is? D. Okay, there we go. That makes sense. Cadbury. Yeah.

I'm going to skip this one, and then let's just breeze through the other ones for sake of time.

All right, I still got an F, but we got one correct answer, which is better than zero correct answers. Yeah, I tricked us. It was a good one. But yeah, I mean it seems like it worked. I think there's definitely more we could do here. We could like show which questions we used the power-up on over here, and there's definitely more we can do. But at the most basic level, I think Claude was able to do the tasks that we assigned it to do.

Which is exciting. This is kind of the power of the GitHub Action, because you didn't really have to run this on your own infra. You can just literally comment on a thread saying please build this for me. It uses your GitHub Action runners and just does the thing.

Let's also look at the PR that we told it to change from blue to green. It's all hex code, so let's just see what it did in the commit. So you see there's two commits, and Claude has added this last one to switch it from blue to green, and it did it for all three of the places where the color was defined, which is awesome.

Okay, I'm not going to go over the last one, the question timer, because we might run out of time. But this hopefully gives you insight into what the Claude GitHub Action can do for you. Let's go back to the presentation now.

## [16:54] GitHub Action recap and architecture

Just as a recap: the Claude GitHub Action as it's implemented today is able to read your code. It's able to create PRs for you from GitHub issues like we just saw. It's able to create commits for you — so if you already have a PR and you comment on it, it can add a commit to an existing branch or an existing PR. It can answer questions. It doesn't have to do something. It can just literally answer questions for you if you don't understand something. You can be like, hey Claude, how does this work, and you can get it to answer questions. And it can of course review your code.

The best part of all of this is that you don't have to take care of the infra. It runs on existing GitHub runners, which almost everyone has configured if you're using GitHub Actions. So that's kind of the really nice thing about this: you don't have to worry about any of the infra.

So how were the actions built? I think I may have mentioned that these actions were built on top of the SDK. The SDK does form the foundation of how these actions were built, and then we have two other actions on top.

We have the Claude Code base action. This is a thin layer that just implements the piece which talks to Claude Code and returns the response from Claude Code. And then we have another action on top of this which is called the PR action, and this action is responsible for all the fancy things that you saw on the PR. So it's responsible for making comments, for the to-do lists, for rendering it the right way, for adding the PR links and things like that.

So it's kind of three layers in which it's built. Both the base action and the PR action are open sourced, so I would encourage you guys to go have a look. Take inspiration from how that works, and maybe that inspires more ideas.

## [18:48] How to install, Bedrock/Vertex caveat, resources

And then finally, you guys can install the Claude GitHub Action today. The easiest way to do this is to open up Claude Code in a terminal in the repo that you want to install it in, and once you open up Claude Code just do `/install-github-action`. And that is going to present you with a nice flow which guides you through configuring your GitHub Action as well as merging it.

So the end result of this would be a PR, which would be a YAML file for your GitHub Action. And once you merge that in and you configure your API keys and things like that, you're off to the races, and you can go ahead and start tagging Claude and using Claude like we just did right now.

Small caveat: if you're a Bedrock or Vertex user, the instructions are a little bit different and a tiny bit more manual. So please have a look at the docs. The docs are pretty comprehensive in helping you set up the GitHub Action for both Bedrock and Vertex.

Cool. Finally, resources. These are resources for things that we've talked about today. If you want to snap a picture, go ahead. The open source repos for both the base action and the Claude Code action are here. And we absolutely love your feedback as well. So if you guys have any feedback on the SDK, on the GitHub Action, or on Claude Code, please go to our public Claude Code GitHub repo and file an issue there, and someone will have a look and get back to you.

Cool, that's all I have for today. Thanks for joining me, and I hope you guys have a good rest of the day.
