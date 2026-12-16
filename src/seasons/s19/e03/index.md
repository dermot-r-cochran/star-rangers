---
layout: base.njk
title: "Episode 3"
eleventyComputed:
  description: "Chapters in Season 19, Episode 3 of {{ site.name }}."
permalink: /seasons/s19/e03/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s19/">Season 19</a></li>
    <li aria-current="page">Episode 3</li>
  </ol>
</nav>

<h1 class="page-title">Season 19 · Episode 3</h1>
<p class="page-intro">
  A place. At the standing-off distance from the mooring there is a dark body, the hull that <a href="/star-rangers/lore/the-tally/">the Tally</a> moored to it three centuries ago, and a few warm lights in the hull. <a href="/star-rangers/characters/tove-strand/">Tove Strand</a>, who flies every other heading by eye, brings her hauler to rest there by a figure that is the Tally's. It is the summer of 2839, and the far-edge run of the <a href="/star-rangers/lore/knarr-line/">Knarr Line</a> has one thing left to do before it turns for home.
</p>
<p class="page-intro">
  One person is to come across: <a href="/star-rangers/characters/tare/">Tare</a>, a reader of the Tally's ledgers. <a href="/star-rangers/characters/calla-brede/">Calla Brede</a> has had more than a year to plan the picture of it, and has the lock lit. One chapter, and a whole short story: it begins with a hull brought to rest and ends with the drive brought up, and seven at a table made for eight.
</p>

{% set seasonNumber = "19" %}
{% set episodeNumber = "3" %}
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
