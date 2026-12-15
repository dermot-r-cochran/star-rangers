---
layout: base.njk
title: "Episode 2"
eleventyComputed:
  description: "Chapters in Season 19, Episode 2 of {{ site.name }}."
permalink: /seasons/s19/e02/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s19/">Season 19</a></li>
    <li aria-current="page">Episode 2</li>
  </ol>
</nav>

<h1 class="page-title">Season 19 · Episode 2</h1>
<p class="page-intro">
  A day at work. Forty days out on the far-edge run, <a href="/star-rangers/characters/calla-brede/">Calla Brede</a> closes the ninth version of her plan for a day that is more than a year off. She has nothing to file until then, and until this leg she had not gone a month without a picture of hers going out. The hull's medic, Ragnhild Haugland, who also keeps the galley, comes to the door on her round and gives an order. On a hull of the <a href="/star-rangers/lore/knarr-line/">Knarr Line</a> a medic's word on rest lies on everyone aboard.
</p>
<p class="page-intro">
  The order is two hours in every day, of which nothing is to come. One chapter, and a whole short story: it begins with a version closed like a file and ends, two weeks on, with a leaf put away.
</p>

{% set seasonNumber = "19" %}
{% set episodeNumber = "2" %}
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
