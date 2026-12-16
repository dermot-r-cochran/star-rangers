---
layout: base.njk
title: "Episode 6"
eleventyComputed:
  description: "Chapters in Season 19, Episode 6 of {{ site.name }}."
permalink: /seasons/s19/e06/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s19/">Season 19</a></li>
    <li aria-current="page">Episode 6</li>
  </ol>
</nav>

<h1 class="page-title">Season 19 · Episode 6</h1>
<p class="page-intro">
  The hull itself. At the midpoint of the leg home from the far edge a <a href="/star-rangers/lore/knarr-line/">Knarr Line</a> hauler takes its drive down, stops its rotor and is swung end for end. It takes an hour. For that hour nothing aboard has weight enough to trust, so the company sits belted at one table, and by the Line's custom nobody speaks. It is the late winter of 2840, two hundred and forty days in from the mooring of <a href="/star-rangers/lore/the-tally/">the Tally</a>, with as many still to fly.
</p>
<p class="page-intro">
  <a href="/star-rangers/characters/tare/">Tare</a>, a reader of the Tally's ledgers, sits the hour with the hull that carries her. When the weight is back the senior pilot, <a href="/star-rangers/characters/tove-strand/">Tove Strand</a>, tells her one thing that she cannot prove, and the reader answers with a count. One chapter, and a whole short story: it begins with a drive going down and ends with a question asked the other way.
</p>

{% set seasonNumber = "19" %}
{% set episodeNumber = "6" %}
{% set hasEpisodeChapters = false %}
<ul class="chapter-list" role="list">
{% for chapter in collections.chapters %}
  {%- if (chapter.data.season ~ "") == seasonNumber and (chapter.data.episode ~ "") == episodeNumber -%}
    {%- if not hasEpisodeChapters %}{% set hasEpisodeChapters = true %}{% endif -%}
    <li class="chapter-list__item">
      <a href="/star-rangers{{ chapter.url }}">
        <span class="chapter-list__code">{{ chapter.data.id | upper }}</span>
        <span class="chapter-list__title">{{ chapter.data.title }}</span>{%- set mins = chapter | readingMinutes -%}{% if mins %}<span class="chapter-list__time">about {{ mins }} min</span>{% endif %}
        {%- if chapter.data.location -%}
        <span class="chapter-list__loc">{{ chapter.data.location }}</span>
        {%- endif -%}
        {%- if chapter.data.description -%}
        <span class="chapter-list__desc">{{ chapter.data.description }}</span>
        {%- endif -%}
      </a>
    </li>
  {%- endif -%}
{% endfor %}
</ul>
{% if not hasEpisodeChapters %}
  <p class="page-intro">This edition carries no chapters of this episode.</p>
{% endif %}

{% include "episode-nav.njk" %}
