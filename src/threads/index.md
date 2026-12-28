---
layout: base.njk
title: "Storyline Threads"
eleventyComputed:
  description: "The independent storylines that group Fian Ilchruinne's seasons — each thread is its own narrative, told in parallel with the others."
permalink: /threads/
---
<img class="page-hero-image" src="/star-rangers/images/hero/timeline-strata.jpg" alt="A cutting through layered volcanic ash: broad bands of cream, tan, brown and grey-black rock curve down across the frame, with a few green shrubs along the top edge." />
<h1 class="page-title">Storyline Threads</h1>
<p class="page-intro">
  A season number marks a position in its own storyline's timeline, not a shared protagonist. <em>Fian Ilchruinne</em> runs independent storylines in parallel — each thread below is a self-contained narrative with its own cast, gathering the seasons that carry it. See <a href="/star-rangers/seasons/">Seasons &amp; Episodes</a> to read chapter by chapter within a thread.
</p>

{% set threads = storylineThreads %}
{% if threads.length %}
<div class="codex-grid">
  {%- for thread in threads -%}
  <a class="codex-card" href="/star-rangers/threads/{{ thread.id }}/">
    <p class="codex-card__category">
      {%- for season in thread.seasons %}Season {{ season }}{% if not loop.last %}, {% endif %}{% endfor -%}
    </p>
    <h2 class="codex-card__title">{{ thread.name }}</h2>
    <p style="font-size:0.9rem;color:var(--color-text-muted);margin-top:0.5rem;font-family:var(--font-ui)">
      {{ thread.description }}
    </p>
  </a>
  {%- endfor -%}
</div>
{#- Season 8 is the church-space thread, carried by the contemplative tier and,
    since 2026-12-28, by the main site; on every other edition it is absent rather than a placeholder
    (CLAUDE.md, the tier gate). On the general tier that leaves a numbered
    list with a gap in it, which a 2026-10-09 site review read as a slip.
    The Official Editions page already names church-space.site, so saying
    where the season lives gives nothing away; Dermot ruled the line in the
    same day. Only the general tier shows it: a narrowed edition is missing
    other seasons too, and the line would single one out. -#}
{%- set hasSeason8 = false -%}
{%- for thread in threads %}{% if thread.id == "church-space" %}{% set hasSeason8 = true %}{% endif %}{% endfor -%}
{%- if edition.tier == "general" and not hasSeason8 %}
<p class="page-intro">
  Season 8 is not missing. It is on the main site and the contemplative editions, listed on the <a href="/star-rangers/official/">Official Editions</a> page.
</p>
{%- endif %}
{% else %}
<p class="page-intro">No storyline threads defined yet.</p>
{% endif %}
