---
layout: base.njk
title: "Episode 5"
eleventyComputed:
  description: "Chapters in Season 19, Episode 5 of {{ site.name }}."
permalink: /seasons/s19/e05/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s19/">Season 19</a></li>
    <li aria-current="page">Episode 5</li>
  </ol>
</nav>

<h1 class="page-title">Season 19 · Episode 5</h1>
<p class="page-intro">
  A thing on a wall. On the fiftieth day of the leg home from the far edge there is a leaf under the board in the common berth of a <a href="/star-rangers/lore/knarr-line/">Knarr Line</a> hauler. It says who has told at the table after the evening meal, for how long, and who has not yet. <a href="/star-rangers/characters/tare/">Tare</a>, a reader of the ledgers of <a href="/star-rangers/lore/the-tally/">the Tally</a>, has made it for the hull that carries her, since it was the one thing aboard that nobody kept. It is the late summer of 2839.
</p>
<p class="page-intro">
  The company reads it and thanks her. That evening nobody at the table begins one. The senior pilot asks the reader an ordinary question, and <a href="/star-rangers/characters/calla-brede/">Calla Brede</a>, the Ranger who rides in beside her, knows a ruled leaf when she sees one. One chapter, and a whole short story: it begins with a leaf put up on a wall and ends with it taken down.
</p>

{% set seasonNumber = "19" %}
{% set episodeNumber = "5" %}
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
