---
title: "CloudNord Review (2027): Disclosed Ryzen 9 7900/7950X Nodes for Minecraft Hosting"
description: "CloudNord names its CPUs (Ryzen 9 7900/7950X and EPYC 4545P on its newest nodes) on plans from $5.19/mo for 4 GB, in 19 locations. Our #2 budget Minecraft host for disclosed hardware."
provider_name: "CloudNord"
provider_url: "https://cloudnord.net"
slug: cloudnord
rating: 8.7
date: 2026-05-24
last_updated: 2026-12-14
locations: ["Nuremberg, DE", "Helsinki, FI", "London, UK", "Stockholm, SE", "Paris, FR", "Amsterdam, NL", "Madrid, ES", "New York, US", "Philadelphia, US", "Washington DC, US", "Boston, US", "Dallas, US", "Phoenix, US", "Portland, US", "Montréal, CA", "Singapore", "Mumbai, IN", "Tokyo, JP", "Brasília, BR"]
starting_price_usd: 5.19
promo_price_usd: 3.89
promo_code: "XMAS25"
promo_note: "25% off for life, applied automatically at checkout (Christmas sale, December 2026)"
starting_ram_gb: 4
cpu: "AMD Ryzen 9 7900 / 7950X or AMD EPYC 4545P on the newest nodes; AMD Ryzen 5 5600X or Intel Xeon E-series on older nodes"
storage: "NVMe SSD, 20-160 GB per plan (100 GiB soft cap by default)"
ddos_protection: true
modpack_support: true
control_panel: "Pterodactyl (heavily customised)"
standout: "Names its CPU fleet (Ryzen 9 7900/7950X and EPYC 4545P on the newest nodes) at a $5.19/mo entry price (4 GB), almost no competitor in this band names the silicon"
faq:
  - question: "Is CloudNord based in Europe?"
    answer: "Yes. Cloud Nord Limited is a UK private limited company registered at Companies House (#13394754); its website lists an address in Manchester. CloudNord lists 19 locations at the same price: seven in Europe (Nuremberg, Helsinki, London, Stockholm, Paris, Amsterdam, Madrid), eight in North America, three in Asia-Pacific and one in South America."
  - question: "How does CloudNord pricing compare to Apex Hosting?"
    answer: "CloudNord's entry plan (Friends) is $5.19/mo for 4 GB and 2 cores, currently $3.89/mo with the XMAS25 code, versus $14.99/mo for Apex's fixed 4 GB plan. At 8 GB, CloudNord's Community plan is $10.39/mo against Apex's $27.99, while disclosing its CPU models."
  - question: "What CPU does CloudNord use?"
    answer: "Per CloudNord, the newest nodes run AMD Ryzen 9 7900 and 7950X and EPYC 4545P, and older nodes run Ryzen 5 5600X and Intel Xeon E-series, all chosen for single-core clock speed. CloudNord does not state the clock speeds its nodes run at. The newer Ryzen 9 and EPYC nodes are the better pick for modded Minecraft."
  - question: "Does CloudNord support modpacks?"
    answer: "Yes. One-click installation is supported for CurseForge, Modrinth, Feed The Beast, Technic, ATLauncher and VoidsWrath. Custom JAR upload is supported for anything outside that catalogue, and the panel handles Forge, NeoForge and Fabric without manual setup."
  - question: "What is the refund policy?"
    answer: "A full refund is available within 3 days of server creation, and CloudNord's terms require a valid reason. A 2-hour free trial with no card is also available. That is shorter than Apex's 7-day window and shorter than most of the industry; it is the single biggest gap in CloudNord's offer for buyers who want a long evaluation runway."
  - question: "Is the control panel Multicraft?"
    answer: "No. CloudNord uses a heavily customised Pterodactyl panel. It is more powerful than Multicraft (live console, SFTP, scheduled tasks, MySQL, subusers) but has a steeper learning curve if you are migrating from a Multicraft-based host like Shockbyte or Apex."
---

CloudNord is our **#2 rated Minecraft host** in both the [best cheap Minecraft server hosting](/guides/best-cheap-minecraft-server-hosting/) and [best Minecraft hosting for modpacks](/guides/best-minecraft-hosting-for-modpacks/) rankings, because they publish which CPUs run their fleet: **AMD Ryzen 9 7900 and 7950X and EPYC 4545P** on the newest nodes, and **Ryzen 5 5600X and Intel Xeon E-series** on older ones, on plans from $5.19/mo for 4 GB. CloudNord says the fleet is chosen for single-core clock speed, which is the spec that actually matters for Minecraft, and almost no other host in this price band names the silicon at all.

Registered as **Cloud Nord Limited** at Companies House (#13394754), with its website listing an address in Manchester, CloudNord lists 19 locations across Europe, North America, Asia-Pacific and South America, all at the same price. It does not try to out-cheap Shockbyte on raw price-per-GB or out-polish Apex on brand recognition. Instead it pitches transparent hardware, simple fixed plans, and a heavily customised Pterodactyl panel, a profile aimed squarely at admins who know what they're buying.

This review reflects pricing and policy details fetched on 24 May 2026. Where CloudNord's public pages were thin on specifics, we cross-referenced with third-party reviews and the provider's own knowledge base. Anything we could not verify is flagged. Pricing, hardware and location details were rechecked on CloudNord's own pages on 14 December 2026.

## Why we rate it 8.7

Four specific reasons put CloudNord ahead of almost every other host at this price:

1. **Disclosed CPU models at a $5.19/mo entry tier.** Mainstream hosts at this price say things like "high-clock CPUs" or "premium hardware." CloudNord says **Ryzen 9 7900 and 7950X and EPYC 4545P** on its newest nodes, and **Ryzen 5 5600X and Intel Xeon E-series** on older ones. That difference (naming the silicon rather than gesturing at it) is the rating. You can look up Cinebench, Geekbench and real-world Minecraft TPS numbers for these chips before you pay. You cannot do that with a "premium" mystery CPU.
2. **The newest disclosed CPUs are genuinely the right CPUs for Minecraft.** The Minecraft server main tick loop is, in practice, single-threaded. World generation, mob AI, redstone and most modded workloads are bottlenecked by how fast a single core can grind through one tick before the next one starts. Going by the chips' public specs, the Zen 4 Ryzen 9 7900 / 7950X and the Zen 5 EPYC 4545P boost to between 5.4 and 5.7 GHz, at or near the top of what the market produces for that workload. A budget host running an older Xeon or a low-clock datacentre EPYC core can have twice the core count and still hit lower TPS on a heavy modpack, because no core is fast enough.
3. **Cores listed per plan.** Each plan names its core count (2 cores on Friends, up to 8 on Network). When we first reviewed CloudNord in May 2026 it described these as full physical cores rather than shared vCPU threads; its current pages just say "cores", so treat that as unconfirmed. If they are full cores, the difference under sustained modded load is real: a stable 20 TPS versus a server that lag-spikes every time a mob farm ticks.
4. **Simple pricing across a wide footprint.** Four fixed plans priced the same in every one of 19 locations and in EUR, GBP, or USD. Seven of those locations are in Europe (Nuremberg, Helsinki, London, Stockholm, Paris, Amsterdam, Madrid) and eight in North America, so European and North American players alike can pick a nearby node, with hardware models you can look up.

The honest framing: there are bigger, better-known hosts in this market. CloudNord is smaller than BisectHosting, Apex or Nodecraft. Its refund window is shorter than industry norms, it has no live chat, and if you land on an older Ryzen 5 5600X or Xeon E-series node rather than one of the newest Ryzen 9 or EPYC nodes, you do not get the newest-generation single-thread advantage. None of that changes the rating, because the rating is built on the specific axis where CloudNord wins: **disclosed hardware quality at a budget price band**.

## Pricing and plans

CloudNord's currency switcher offers EUR, GBP, and USD, and plan prices are the same number in each. Java Edition starts at $5.19/mo (€5.19, £5.19) for 4 GB and 2 cores; the current Christmas code XMAS25 (25% off for life, applied automatically) brings that to $3.89. Crossplay (Geyser) hosting starts at €6.39/mo, or €4.79 with the promo. Pricing rechecked on CloudNord's own pages on 14 December 2026.

CloudNord no longer offers its old à la carte RAM/CPU builder. As of our December 2026 recheck it sells four fixed Java plans, priced the same in all 19 locations (there is no longer a North America surcharge). Prices are the same number in EUR, GBP, and USD rather than an exchange-rate conversion, so the USD figures below are CloudNord's own:

| Plan | RAM | CPU cores | Storage | Regular (USD/mo) | With XMAS25 promo |
|---|---|---|---|---|---|
| Friends | 4 GB | 2 | 20 GB NVMe | $5.19 | $3.89 |
| Community | 8 GB | 4 | 40 GB NVMe | $10.39 | $7.79 |
| Pro | 16 GB | 6 | 80 GB NVMe | $19.99 | $14.99 |
| Network | 32 GB | 8 | 160 GB NVMe | $37.32 | $27.99 |

A few things worth flagging:

- **The current promo is "for life".** The XMAS25 code (25% off) is applied automatically at checkout and, per CloudNord, stays on every renewal. We list the regular price as the starting price, as we do for every host, because promo codes come and go.
- **Billing discounts**: saving a card for auto-renewal takes 5% off each renewal, paying for 3 months saves 5%, and paying for 12 months gives 3 months free.
- **Add-ons**: the only resource add-on at checkout is +2 GB RAM for €4.49/mo (seen on the Friends plan). A dedicated IP is +€4.89.
- **Refund window**: a full refund is available within 3 days of server creation (not payment time), and CloudNord's terms require a valid reason. That is shorter than Apex's 7 days and shorter than most of the industry; if you need long evaluation runways, this is the single biggest gap in the offer. A 2-hour free trial with no card is also available.
- **Payment**: Stripe (cards) and PayPal. We could not confirm cryptocurrency payments on the current site.
- **Storage**: 20-160 GB NVMe depending on plan, with a 100 GiB soft cap by default; increases are approved on request.

Per GB, the fixed plans are cheap: the 4 GB Friends plan works out to about $1.30/GB at the regular price, and the 32 GB Network plan to about $1.17/GB. Compared with [BisectHosting](/reviews/bisecthosting/)'s single BisectOne plan (a flat ~$3/GB), CloudNord is meaningfully cheaper at every size it offers.

## Performance and hardware

This is where CloudNord earns its rating. Unlike most budget and mid-market Minecraft hosts, CloudNord publicly discloses its CPU lineup, and the silicon is genuinely strong:

CloudNord's own wording: "The newest nodes run AMD Ryzen 9 7900 and 7950X and EPYC 4545P; older ones run Ryzen 5 5600X and Intel Xeon E-series, all chosen for single-core clock speed." The spec figures below are each chip's public manufacturer specs, not CloudNord claims; CloudNord does not state the clock speeds its nodes actually run at.

**Newest nodes:**

- **AMD Ryzen 9 7900**: public specs 12 cores, 24 threads, up to 5.4 GHz boost. Zen 4 architecture, excellent single-thread performance, which is exactly what Minecraft's main tick loop needs.
- **AMD Ryzen 9 7950X**: public specs 16 cores, 32 threads, up to 5.7 GHz boost. Zen 4, the fastest single-thread chip in the disclosed fleet on paper.
- **AMD EPYC 4545P**: public specs 16 cores, 32 threads, up to 5.4 GHz boost. Zen 5 server silicon built on the same AM5 platform as desktop Ryzen, so unlike most EPYC parts it is a high-clock chip.

**Older nodes:**

- **AMD Ryzen 5 5600X**: public specs 6 cores, 12 threads, up to 4.6 GHz boost. Zen 3, still decent on single-threaded workloads but a generation behind the Ryzen 9 nodes.
- **Intel Xeon E-series**: CloudNord does not state which Xeon E model. Treat these as the older tier of the fleet.

Which CPU you get depends on the node, and CloudNord does not let you cherry-pick the chip at checkout. According to their support, you can request a move post-signup if you specifically want one of the newest nodes (they are the preferred choice for heavily modded packs because of their stronger per-core performance under sustained load). This is a genuine caveat: if you land on an older Ryzen 5 5600X or Xeon E-series node and the newer nodes are full, you have the older silicon until capacity opens up.

**Why the clock matters more than the core count for Minecraft.** The Minecraft server runs its world simulation on a single main thread. Every 50 ms (20 ticks per second), one core has to finish processing all entities, blocks, redstone, AI and chunk updates before the next tick starts. Miss that window and TPS drops. Adding more cores does not help past a small amount of background work (chunk I/O, network); what helps is making the main core faster. The Zen 4 and Zen 5 cores in CloudNord's newest nodes (5.4 to 5.7 GHz public boost specs) are at the top end of what the CPU market produces. A budget host running 2.4 GHz datacentre EPYC cores can have four times the thread count and still lose to CloudNord on a heavy modpack, because the bottleneck is single-thread, not parallel.

Storage is NVMe SSD across the fleet, with "DDR4 or DDR5 memory to match its CPU" (CloudNord's wording; newer servers use DDR5). Network port speed is not stated on CloudNord's current pages. When we first reviewed CloudNord in May 2026 it advertised "full CPU cores" rather than the vCPU/thread allocation most competitors use; its current pages list cores per plan without saying whether they are physical cores, so treat that as unconfirmed. The distinction matters: a "1 vCPU" plan on a competitor often means a single hyperthread shared with other tenants.

The honest caveat is that we cannot independently benchmark every node. Smaller hosts can have wildly different experiences node-to-node, depending on how aggressively they pack tenants. CloudNord's third-party reviews and Trustpilot footprint (high overall rating across several hundred reviews as of May 2026) point to a host that does not oversell heavily, which matches the experience you would expect from a provider running current-generation Ryzen 9 and EPYC hardware rather than chasing rock-bottom prices.

## Datacenter locations

CloudNord lists 19 locations, all at the same price (locations rechecked on CloudNord's own pages on 14 December 2026):

- **Europe (7)**: Nuremberg, Helsinki, London, Stockholm, Paris, Amsterdam, Madrid
- **North America (8)**: New York, Philadelphia, Washington DC, Boston, Dallas, Phoenix, Portland, Montréal
- **Asia-Pacific (3)**: Singapore, Mumbai, Tokyo
- **South America (1)**: Brasília

For a player base in the UK, Benelux, France, Germany, the Nordics or Iberia, the seven European locations put a node close to almost everyone; Helsinki and Stockholm cover the Nordics directly, and Madrid covers Iberia. Nuremberg in particular is one of the best-connected datacentre markets in continental Europe and is the location used by Hetzner, OVH and most of the serious German hosting community.

The footprint is no longer EU-first in any meaningful sense: North America now has more locations (eight, spread from the East Coast through Dallas and Phoenix to Portland, plus Montréal) than Europe does. Coverage elsewhere is thinner: three Asia-Pacific locations (no Australian location is listed) and one in South America. CloudNord does not state which CPU runs in which location, and we have not independently tested latency from every region, so North American buyers should still compare against [BisectHosting](/reviews/bisecthosting/) or [Apex Hosting](/reviews/apex-hosting/), but geography is no longer a reason to rule CloudNord out.

For European players, the case is strongest. A lot of "European" Minecraft hosting offered by US-headquartered providers actually routes through one or two Tier-3 EU datacentres with mediocre peering. CloudNord being UK-incorporated and running seven European locations gives it a real latency advantage for European players, something neither [Server.pro](/reviews/server-pro/) nor most US-first competitors can match.

## Features

The standard checklist is well covered:

- **Control panel**: a heavily modified Pterodactyl panel at game.cloudnord.net. More flexible than Multicraft, with live console, SFTP, scheduled tasks, MySQL databases, subuser management, and one-click modpack installs. Slightly steeper learning curve if you are coming from Multicraft on Apex or Shockbyte.
- **Modpack support**: one-click installation across CurseForge, Modrinth, FTB, Technic, ATLauncher and VoidsWrath, with custom JAR upload supported. This is one of the most comprehensive modpack launcher catalogues in the budget tier.
- **Backups**: automatic scheduled backups are included, with additional slots available as a paid add-on.
- **DDoS protection**: included on every plan; CloudNord does not break out the mitigation capacity in marketing material.
- **Free migrations**: assisted migration is available from other hosts on request.
- **Crossplay (Geyser/Floodgate)**: supported as a distinct product tier so Bedrock players can join Java servers.
- **Server versions**: Vanilla, Paper, Spigot, Purpur, Fabric, Forge, NeoForge and most major server JARs supported.
- **Subdomain**: free subdomain included; custom domains supported.

What is missing relative to larger competitors: there is no managed plugin marketplace, no proprietary "easy mode" GUI on top of Pterodactyl, and the knowledge base is smaller than Apex's or Bisect's. You are expected to be at least vaguely comfortable with Pterodactyl conventions.

## Support

Support is via ticket system and Discord, with a published knowledge base. There is **no live chat and no phone line**. If you need an instant human response at 2 AM, this is not the host for you. Languages: CloudNord advertises 25+ language options across its panel and storefront, though primary support is in English.

Third-party reviews consistently describe ticket response times in the range of "a few hours" to "under 24 hours", with Discord often faster for non-billing issues. This is broadly consistent with what you would expect from a smaller team: quicker turnaround on technical issues than a larger host, but no guarantee of around-the-clock first response.

Trustpilot sentiment as of May 2026 is strongly positive, with reviewers repeatedly highlighting personal attention from support staff and willingness to migrate or reconfigure on request. The flip side, also consistent with a smaller team, is that complex cases can occasionally bounce between ticket replies rather than getting resolved in a single touch.

## Pros and cons

### Pros

- **Discloses its CPU models** (Ryzen 9 7900 / 7950X and EPYC 4545P on the newest nodes, Ryzen 5 5600X and Xeon E-series on older ones) at a $5.19/mo entry (4 GB), almost no competitor in this price band does this.
- **Single-thread performance prioritised**: CloudNord says its fleet is "chosen for single-core clock speed", and the newest Zen 4 / Zen 5 chips are at the top of the market on that axis. Minecraft's main tick loop is single-threaded.
- **Cores listed per plan** (described as full physical cores in May 2026; current pages don't specify).
- **19 locations at one price**: seven in Europe (real low latency for European players, not US datacentres pretending to serve Europe), eight in North America, three in Asia-Pacific and one in South America. GBP-native pricing from a UK-registered company.
- **Simple fixed plans** from $5.19/mo for 4 GB, with the same price in every location. Current promo: XMAS25, 25% off for life.
- **Comprehensive modpack launcher support**: one-click installation across CurseForge, Modrinth, FTB, Technic, ATLauncher and VoidsWrath.
- **Pterodactyl panel** with live console, SFTP, scheduled tasks, MySQL and subuser management.
- **Personal support** that tends to respond within hours, with high Trustpilot scores.

### Cons

- **3-day refund window** (from server creation; a valid reason is required) is shorter than industry norm (Apex offers 7 days). The single biggest gap in the offer.
- **GBP-default pricing** means headline USD/EUR figures move with FX; not ideal if you want a predictable bill.
- **Pterodactyl learning curve** is steeper than Multicraft if you are migrating from Apex or Shockbyte.
- **Smaller than BisectHosting / Apex / Nodecraft**: smaller knowledge base, smaller support team.
- **Thin coverage outside Europe and North America**: three Asia-Pacific locations, one in South America, and no Australian location listed.
- **No node-level CPU selection at checkout**: you can request one of the newest nodes post-signup, but not guarantee it during signup. If you land on an older Ryzen 5 5600X or Xeon E-series node, you have older silicon without the newest-generation single-thread advantage.
- **No live chat or phone**; ticket and Discord only.
- **"Unlimited" storage is soft-capped**: increases require a support request.

## Who is CloudNord for?

CloudNord makes the most sense for:

- **European players** who are tired of paying for "EU" hosting that is actually a single rack in Frankfurt routed via New York. Seven European locations, from Helsinki and Stockholm to Madrid, cover Europe properly.
- **Performance-per-dollar seekers** running modded packs in the 6-12 GB RAM band, where named high-clock CPUs produce noticeably better TPS than Multicraft-based budget hosts at similar prices.
- **Anyone who wants to know what CPU is running their server.** Most hosts at this price point will not tell you. CloudNord will, and the answer is a good one.
- **Pterodactyl-comfortable admins** who want SFTP, scheduled tasks and proper subuser management without paying enterprise prices.

It is probably not the right pick if you want the cheapest possible 1 GB hobby box (Shockbyte and similar budget shops will beat it), if you specifically need Multicraft, if you require 24/7 live chat with a large support organisation, or if your player base is in Australia, which has no listed location. [ServerPrism](/reviews/serverprism/) is a closer EU-focused competitor if you want a similar profile from a different small operator, and [Apex Hosting](/reviews/apex-hosting/) remains the safer default if hand-holding matters more than hardware.

## Verdict

CloudNord earns **8.7/10** on the strength of a single, narrow but unusually important claim: on plans from $5.19/mo they publish the CPUs their fleet runs on, and the newest nodes use Ryzen 9 7900 / 7950X and EPYC 4545P, high-clock Zen 4 and Zen 5 chips that suit Minecraft's single-threaded main loop. Simple fixed plans priced the same across 19 locations, a strong seven-location European presence and comprehensive modpack launcher support reinforce the case. The trade-offs are real and disclosed: a 3-day refund window that's shorter than industry norm, no live chat, a smaller team than BisectHosting or Apex, and older Ryzen 5 5600X and Xeon E-series nodes that don't carry the newest chips' single-thread advantage, with no way to pick your node at checkout. For European admins who care about hardware quality at a budget price, it is one of the easiest small hosts to recommend with confidence, and our #2 pick in both the [cheap Minecraft hosting](/guides/best-cheap-minecraft-server-hosting/) and [modpack hosting](/guides/best-minecraft-hosting-for-modpacks/) guides.

## Frequently asked questions

### Is CloudNord based in Europe?

Yes. Cloud Nord Limited is a UK private limited company registered at Companies House (#13394754); its website lists an address in Manchester. CloudNord lists 19 locations at the same price: seven in Europe (Nuremberg, Helsinki, London, Stockholm, Paris, Amsterdam, Madrid), eight in North America, three in Asia-Pacific and one in South America.

### How does CloudNord pricing compare to Apex Hosting?

CloudNord's entry plan (Friends) is $5.19/mo for 4 GB and 2 cores, currently $3.89/mo with the XMAS25 code, versus $14.99/mo for Apex's fixed 4 GB plan. At 8 GB, CloudNord's Community plan is $10.39/mo against Apex's $27.99, while disclosing its CPU models. Apex still has the edge on knowledge base size and managed-service polish; CloudNord wins on raw price-per-performance and European latency.

### What CPU does CloudNord use?

Per CloudNord, the newest nodes run **AMD Ryzen 9 7900 and 7950X and EPYC 4545P**, and older nodes run **Ryzen 5 5600X and Intel Xeon E-series**, "all chosen for single-core clock speed". CloudNord does not state the clock speeds its nodes run at, or which Xeon E model the older nodes use. The newer Ryzen 9 and EPYC nodes are the better pick for modded Minecraft because of their stronger per-core performance (newer Zen 4 and Zen 5 architectures), the spec that matters for Minecraft's single-threaded main tick loop.

### Does CloudNord support modpacks?

Yes. One-click installation is supported for CurseForge, Modrinth, Feed The Beast, Technic, ATLauncher and VoidsWrath. Custom JAR upload is supported for anything outside that catalogue, and the panel handles Forge, NeoForge and Fabric without manual setup.

### What is the refund policy?

A full refund is available within 3 days of server creation, and CloudNord's terms require a valid reason. A 2-hour free trial with no card is also available. That is shorter than Apex's 7-day window and shorter than most of the industry; it is the single biggest gap in CloudNord's offer for buyers who want a long evaluation runway.

### Is the control panel Multicraft?

No. CloudNord uses a heavily customised Pterodactyl panel. It is more powerful than Multicraft (live console, SFTP, scheduled tasks, MySQL, subusers) but has a steeper learning curve if you are migrating from a Multicraft-based host like Shockbyte or Apex.
