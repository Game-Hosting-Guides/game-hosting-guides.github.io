---
layout: default
title: "Modpack Server Hosting: Requirements & Best Hosts for Popular Packs (2027)"
description: "Server requirements and the best hosts for popular Minecraft modpacks: how much RAM each pack needs, which Java and loader to run, and what each host charges at that size."
permalink: /modpack-server-hosting/
image: /assets/img/og-guides.png
---

<section class="hero">
  <span class="eyebrow">Modpack hosting</span>
  <h1>Modpack server hosting</h1>
  <p class="lede">Every popular modpack needs a different amount of RAM, a different Java version, and sometimes a different loader. Pick your pack to see what its server needs and what each of the hosts we review charges at that size.</p>
</section>

{% assign packs = site.modpacks | sort: "title" %}
<ul class="review-grid">
{% for m in packs %}
  {% assign pack = site.data.modpacks.packs | where: "slug", m.pack | first %}
  <li>
    <a class="review-card" href="{{ m.url | relative_url }}">
      <span class="card-rating" style="background:transparent; color:var(--accent-strong); padding:0;">{{ pack.loader }} &middot; {{ pack.minecraft_version }}</span>
      <div class="card-title">{{ pack.display_name | default: pack.name }}</div>
      <p class="card-desc">{{ pack.summary | truncate: 150 }}</p>
      <div class="card-meta">
        <span><strong>RAM</strong> {{ pack.ram_recommended.small }}-{{ pack.ram_recommended.large }} GB</span>
        {% if pack.mod_count.approx %}<span><strong>Mods</strong> ~{{ pack.mod_count.approx }}</span>{% endif %}
      </div>
    </a>
  </li>
{% endfor %}
</ul>

## How these pages work

Each pack page lists the same five hosts we rate highest for modded Minecraft, in the order of our [overall reviews](/best-minecraft-server-hosting/). What changes from pack to pack is what matters when you buy: how much RAM the pack needs, and therefore which plan you need at each host and what it costs. Prices are each host's regular monthly rate, checked on its own site; current promo codes are shown separately. For the reasoning behind the RAM figures, see our [RAM guide](/guides/minecraft-server-ram/) and [best hosting for modpacks](/guides/best-minecraft-hosting-for-modpacks/).

<p style="margin-top:2em;"><a href="{{ '/guides/' | relative_url }}">&larr; All guides</a></p>
