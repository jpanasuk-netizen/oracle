# make money with claude fable 5.1 on autopilot (full guide) — everestchris6

- Source: https://x.com/everestchris6/status/2095889228387512566 (X article, 2026-09-04)
- Extracted via fxtwitter API 2026-09-05

---

claude fable 5.1 is out and it's the most capable model anthropic has shipped. here's a business model you can set up with it today that runs on autopilot.
it works like this. you deploy a ready-made business on whop and sell into a niche. then you build the version other people deploy, and you earn from every one of them.
a whop blueprint is a whole business that is basically already built. the products, the pricing, the payment wiring, all of it.
there are two ways to make money with that, and they're different businesses. the first is you deploy a blueprint and run it yourself. 

the second is you build the blueprint, and every business that deploys yours earns you a cut of whop's gross profit on their sales, for as long as they run.
by the end of this guide you'll know:
why an always-on agent is the right fit for this
how the whop cli runs the whole business
how whop blueprints work and pay out
how to deploy a business and sell into a niche
how to build a blueprint and onboard businesses onto it
how whop's partner program stacks on top of all of it
how to run whop ads and get paid on other people's spend
 
the three main pieces
hermes is the agent that runs the biz model. it has its own machine, its own terminal.
an agent that's meant to check whop stats every morning, prepare outreach batches, and watch the gallery for competition needs to always be there. hermes also holds the whop cli login, api keys, and runs the whole schedule.
the whop cli
the cli puts the whole of whop into the terminal. 

51 command groups covering products, plans, checkout, payments, payouts, ads, stats, apps, partners and the rest. every command works non-interactively.
blueprints
a blueprint is basically a real business that's running. the gallery at whop.com/blueprints is not really a template library. each entry is someone's actual business, and deploying it gives you your own copy.
deploying sets up three things. your products, copied across with their pricing plans, images and store styling. your site, live at your own whop.site address. and the wiring between them so the site takes payments too.
curated blueprints are the ones whop has verified, sorted by how many businesses have been created from them. 

community blueprints are everything else anyone has published. each card shows the deploy count, which is an important stat.
 
step 1, setting up hermes
open claude, or cursor if that's what you use, give it the hermes docs, and tell it to do the whole thing on railway.
two things to have ready before you paste this. a railway account, and a telegram bot token, which you get by messaging @BotFather on telegram and following the prompts. 
paste this into claude:
 
once hermes replies on telegram, step 1 is done. 

step 2, connecting whop
now hermes is running with fable 5.1 inside it. this step gives it whop.
send this to hermes on telegram:
 
the middle three lines are the fable 5.1 settings. it issues one tool call per turn unless you tell it to batch, and it answers from memory at low effort.
method one, deploy a business
this is the faster one. pick a blueprint, deploy it, point it at people, sell.
a blueprint is a starting point, and the question is not whether the site looks good or bad, it's whether the people it's built for have a problem people pay to have gone.
the niche question.
the gallery answers half of this for you. the deploy count on each card is demand evidence. a blueprint with hundreds of businesses on it is a category people are actively building in
 
deploy or clone.
there are two ways in and they're for different situations.
deploying from the gallery: you get the products and the site as they are. that's right when the blueprint's structure fits and all you need to change is the words and the prices.
cloning is for when something about how the site works needs to change. it downloads the production build, registers it as your app, and from there it's an ordinary project the agent can edit and deploy.
 
 
the products.
a deployed blueprint comes with the original business's products. they may or may not be what your niche wants.
 
finding buyers.
 
the batch approval is separate from the deploy approval. approving a business and approving a couple hundred messages are two different decisions.
social stays manual but email can be automated btw. but on the big platforms, they detect automated posting and the accounts get banned.
once the outreach data has told you which message converts, that message is your first ad. the ads layer further down covers how to run it.
reading the numbers.
whop stats list gives you the metric catalog and whop stats get pulls any of them for a date range. the site also ships with whop's pixel installed, so page views and checkout events are tracked.
 
the kill metric.
 
that's method one. deploy, customise the copy, sell to the people who complained, and kill it fast if it doesn't work. 

the whole loop is just a few days and that's the point. you can run it in multiple niches at a time and see what works.
method two, build the blueprint
this is the slower one and the bigger one.
when a business deploys your blueprint, you earn 10% of whop's gross profit on the sales that site makes. 

it comes out of whop's share. it's tied to the deployed site. and it's recurring, per business, for as long as they run.
so one blueprint with twenty businesses on it is earning from twenty businesses you don't run. that's a different shape from method one.
what 10% of whop's gross profit actually is.
it's not 10% of the business's revenue. whop takes its share ("fee") of each sale, and you get 10% of that.
what makes it a real business is the count and the recurrence. it's per business, it's every sale for as long as they run, and you're not doing the work for any of them once they're deployed.
 
the partner program stacks on this.
whop has a partner program separate from blueprints. you enroll once, you get a referral link, and every business you bring onto whop through that link earns you a share of what whop makes from them.
sales, which is whop's gross profit on the business's product sales. ad spend, where your share is of the spend itself. transfers, whop's profit on platform balance movements. and card interchange, whop's profit when the business uses whop cards.
there are two tiers. first tier is a business you referred directly. second tier is a business referred by someone you referred, and you earn a smaller share on those too.
the blueprint 10% is described in whop's own docs as the same model as referring a business. so when you onboard a business onto your blueprint, and they came onto whop through your partner link, you have both. 

the blueprint cut on their sales and the partner earnings across all four sources.
the earnings are also readable from the api and the cli. whop partners lists everything you've referred, what each has produced, and whether it's settled, pending or paid. there's also a public leaderboard of referrers by earnings, which is worth looking at to see what the top is actually doing.
picking the niche.
the niche question changes here. in method one you wanted buyers with a problem. here you want businesses that don't have a blueprint yet and would deploy one if it existed.
 
a niche full of businesses with bad sites and phone bookings is a niche that would deploy a blueprint. 
building it.
you build it as a real business, because that's what it is. every blueprint in the gallery is a running business, and yours has to be one too.
 
your blueprint is now a real business in the gallery and the card shows how many deployed from it.
publishing and the gallery.
once it's run for a couple weeks and the list of what a deployer would still have to change is empty, you publish.
onboarding businesses.
this is the method two version of finding buyers. the buyer is a business, and what they're buying is not really deploying your blueprint, it's the site they get by doing it.
 
showing them their own business live before they've done anything is the whole pitch. their own site with their own prices on it asks them to click deploy.
the referral link line is what stacks the partner earnings on top of the blueprint cut.
and once a business is deployed, offer to run their ads. whop has an advertiser role that gives you their ads dashboard. so you can be their media buyer without them handing you the business. that's a retainer on top, and it's covered in the ads layer below.
reading what you've earned.
 
how the two fit together
the version that works is running method one in a niche, learning what those buyers wanted from the businesses you deployed, and then building the blueprint for that niche in method two, because you already know what's missing.
the first one funds the second and the second one compounds. and every business you onboard in method two came onto whop through your link, so the partner earnings run underneath all of it.
the ads layer
everything above gets a business live and sells to the people you found by hand. whop ads is what runs on top once you know what converts, and it closes the loop, because the money a business earns on whop can go straight back into its ads the same day.
what whop ads actually is.
it's whop's own agency accounts on the platforms you'd already advertise on, run from the whop dashboard rather than from meta ads manager. meta is also integrated now, with facebook and instagram. tiktok, google, snapchat, x and reddit are listed as coming.
there's nothing to pay to use it, you just pay for the ad spend and that's it.
three things make it different from running your own meta account.
the account standing. whop's agency accounts sit at meta's top tier, which means priority in the auction, lower cost per thousand at scale, you get a meta rep plus a whop account manager rather than the standard one.
the pixel. whop owns the payment stack, so its pixel attributes conversions from real payment data rather than browser signals.

it's provisioned automatically when you connect your accounts, seeded with your existing whop sales, and every blueprint ships with it already installed. 

the funding. you can fund campaigns from your pending whop balance the same day, rather than waiting for a few days for revenue to become available which is really cool.
 
how it fits method one.
by the time you've run outreach for two weeks, you know which message got replies and which checkout link got clicks. that's the creative brief. 
 
the cli has an ads command group too. the prompt above launches from the dashboard because that's where the budget control sits, and the agent does the preparation and the reporting around it.
how it fits method two.
this is where it gets interesting, because the partner program pays on ad spend.
of the four partner income sources, one is ad spend, and your share on that one is of the spend itself rather than of whop's profit. so a business you referred that runs whop ads is earning you a cut every time they fund a campaign.
once a business has deployed your blueprint through your link, you offer to run their ads. they give you the advertiser role, which is basically their ads dashboard. 

you charge a retainer for the media buying. and underneath the retainer, every dollar they spend is paying you the partner share on ad spend as well.
so for one onboarded business you have the blueprint cut on their sales, the partner cut on their sales, the partner cut on their ad spend, and a retainer for running the ads.
 
what it's allowed to do without asking
set this before you turn on the schedule.
 
the cli has no sandbox. the only thing between the agent and your production account is the permissions on the key.
the schedule
 
 where to start
deploy one blueprint in a niche you already know something about.
method one is the fast feedback. you find out in a few days whether the niche buys, and everything you learn about what they wanted from the deployed site is the brief for the blueprint.
enrol as a partner on day one, then build the blueprint for that niche, run it yourself for two weeks, and only publish once it's taken real payments.
then onboard. every business through your link. the first few tell you what the blueprint is missing.

ads come last, and only once outreach has told you which message converts. running ads before you know that is paying to find out what the outreach would have told you for free.
hope you have fun setting this up.
join here for more value: https://t.me/+pbCBBtUEtu1lZDA1