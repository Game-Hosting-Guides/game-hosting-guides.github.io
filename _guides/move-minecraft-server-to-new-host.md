---
layout: guide
title: "How to Move a Minecraft Server to a New Host Without Losing Anything (2027)"
description: "Step-by-step guide to migrating a Minecraft server between hosts: what to copy, version and UUID pitfalls, DNS cutover without downtime, and when to cancel the old plan."
category: "Educational"
slug: move-minecraft-server-to-new-host
date: 2026-12-08
last_updated: 2026-12-08
reading_time: 8
related_reviews: [bisecthosting, apex-hosting, shockbyte, cloudnord, nodecraft]
faq:
  - question: "Can I move my Minecraft world to a different host?"
    answer: "Yes. A Minecraft server is just a folder of files, so moving it means copying that folder from the old host to the new one over SFTP, matching the Minecraft and server-software versions, and pointing your players at the new address. Your world, builds, inventories and plugin data all come with it if you copy the whole server directory."
  - question: "Will players lose their inventories when I switch hosts?"
    answer: "Not if you copy the full world folder (which contains playerdata) and keep online-mode the same on both servers. Player data is stored by UUID, and online-mode=true and online-mode=false produce different UUIDs for the same player — so flipping it during a migration makes everyone look like a new player."
  - question: "How long does a Minecraft server migration take?"
    answer: "For a small vanilla or plugin server, under an hour including testing. Large modded worlds with tens of gigabytes of pre-generated chunks take longer, mostly in download and upload time. Plan the cutover for your quietest time of day and keep the old server running until the new one is verified."
  - question: "When should I cancel my old Minecraft host?"
    answer: "After the new server has been running with real players for a few days and you have an off-site copy of the final world. Refund windows on the new host are short — often 72 hours to 7 days — so do your testing on the new host first, and only then let the old plan lapse."
---

Moving a Minecraft server to a new host sounds risky, but a server is just a folder of files. If you copy the **whole server directory**, keep the **same Minecraft and server-software versions**, keep **online-mode unchanged**, and leave the old server running until the new one is verified, nothing gets lost. Most failed migrations come from skipping one of those four things, not from anything difficult.

This guide walks through the move in order, from the final save on the old host to cancelling it.

## Before you start: don't cancel anything yet

Order the new plan first and leave the old one running. You want both servers alive at the same time so you can compare them, and so you can fall straight back if something goes wrong. A few days of overlapping billing is cheap insurance.

Two things to check on the new host before you commit:

- **The refund window.** Across the hosts we review it ranges from 72 hours to 7 days (details in our [deals guide](/guides/minecraft-hosting-deals-promo-vs-renewal/)). Do your testing inside that window.
- **The datacenter region.** Pick the one closest to most of your players. If you're moving to fix lag, check first whether the problem was distance rather than hardware ([location guide](/guides/minecraft-server-datacenter-location/), [lag guide](/guides/why-is-my-minecraft-server-lagging/)).

## Step 1: Stop the old server cleanly

Never copy a world while the server is running. Minecraft writes region files constantly, and a copy taken mid-write can come out corrupted.

1. Announce the maintenance window to your players.
2. Run `save-all` in the console, wait for the save to finish, then run `stop`.
3. Confirm in the panel that the server is fully offline before downloading anything.

## Step 2: Download the entire server directory

Copy everything, not just the world. Every panel in our reviews gives you file access over SFTP: Multicraft at [Apex Hosting](/reviews/apex-hosting/) and [Shockbyte](/reviews/shockbyte/), Starbase at [BisectHosting](/reviews/bisecthosting/), heavily customised Pterodactyl at [CloudNord](/reviews/cloudnord/), and NodePanel at [Nodecraft](/reviews/nodecraft/). Use any SFTP client, such as FileZilla or WinSCP.

What you need, at minimum:

- **World folders:** `world`, plus `world_nether` and `world_the_end` on Paper/Spigot-style servers. On vanilla the other dimensions live inside `world` itself. Bedrock keeps worlds under `worlds/`.
- **`plugins/` or `mods/` and `config/`** at the exact versions you're running.
- **`server.properties`**, plus `whitelist.json`, `ops.json` and the ban lists.
- **Plugin data** such as permissions, economy balances, land claims and warps. Most of it lives inside each plugin's folder, but some setups store it in an external database (MySQL). If yours does, export that too.

For big modded worlds, many panels can compress the server into an archive first, which is much faster to download than thousands of small files. Whatever you download, keep it somewhere that isn't either host. It's your rollback copy, and our [backups guide](/guides/minecraft-server-backups/) explains why that copy should live off-site.

## Step 3: Match versions on the new host

Most broken migrations fail here. On the new host, install **exactly the same** setup before uploading anything:

- The same **Minecraft version**. Upgrading and moving at the same time makes problems impossible to diagnose, so move first and upgrade later.
- The same **server software and build**: Paper, Purpur, Fabric, Forge or NeoForge.
- The same **mod and plugin versions**. For modpacks, use the same pack version. Players' clients still need to match it too.
- A compatible **Java version**. Modern Minecraft needs a recent Java, and most panels let you pick it in the startup settings.

Start the fresh install once so it creates its folders, then stop it.

## Step 4: Upload and start

Upload your files over the fresh install, replacing the generated ones. Then check `server.properties` before starting:

- **`level-name`** must match your world folder's name, or the server will quietly generate a brand-new world.
- **`online-mode`** must match what the old server used. Player data is keyed by UUID, and online-mode on and off produce different UUIDs for the same player. Flip it and every player loses their inventory and position, even though the world itself looks fine.
- **Server port** is set by the host's panel. Use the address and port the new host gives you.

If you're moving a vanilla world onto Paper or Spigot, the server splits the Nether and End into separate folders automatically on first start. Going the other way, from Paper back to vanilla, needs those folders moved back by hand.

## Step 5: Test before anyone else joins

Join yourself and check the things that actually go wrong:

- Your inventory and position are intact. If they aren't, the cause is almost certainly online-mode or a missing `playerdata` folder.
- Builds load in every dimension, including far-out chunks.
- Permissions, ranks, economy balances and claims work.
- Run `/tps` (or Spark) with a few players online. You should see a steady 20.

Then bring two or three regulars on at your normal busy time. That's the real test of whether the new host performs better, and it needs to happen inside the refund window.

## Step 6: Point your players at the new server

If your players connect with the host's IP address, give them the new one. That's the whole cutover.

If you use your own domain, update its DNS record. One step that saves headaches: a day before the move, lower the record's TTL to a few minutes. Players then pick up the change quickly instead of hitting the old server for hours.

- **Java on the default port (25565):** an `A` record pointing your domain at the new IP is enough.
- **Java on a non-default port:** add an SRV record (`_minecraft._tcp.yourdomain`) pointing at the new host and port, so players can still connect with just the domain name.
- **Bedrock:** clients don't use SRV records, so players need the domain and port (default 19132).
- **If your DNS is on Cloudflare,** leave Minecraft records unproxied (grey cloud). Cloudflare's normal proxy only carries web traffic.

## Step 7: Keep the old server for a few days, then cancel

Leave the old server stopped but intact for a few days in case you need something you forgot to copy. Once the new server has run smoothly with real players, take one final off-site backup and cancel the old plan.

## Common migration mistakes

1. **Copying while the server was running,** which causes corrupted region files.
2. **Copying only the world,** leaving plugins, configs and permissions behind.
3. **Changing Minecraft version during the move.** Do one thing at a time.
4. **Flipping online-mode,** so everyone shows up as a new player.
5. **Wrong `level-name`,** so the server generates a fresh empty world.
6. **Cancelling the old host first,** leaving no way back if something is missing.

If you're moving because the old host was too slow, check that the new one names its CPU before you pay. Our [comparison](/best-minecraft-server-hosting/) lists the disclosed hardware for every host we've reviewed.
