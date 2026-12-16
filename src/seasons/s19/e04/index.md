---
layout: base.njk
title: "Episode 4"
eleventyComputed:
  description: "Chapters in Season 19, Episode 4 of {{ site.name }}."
permalink: /seasons/s19/e04/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s19/">Season 19</a></li>
    <li aria-current="page">Episode 4</li>
  </ol>
</nav>

<h1 class="page-title">Season 19 · Episode 4</h1>
<p class="page-intro">
  A watcher. On the leg home from the far edge a <a href="/star-rangers/lore/knarr-line/">Knarr Line</a> hauler has seven aboard, and one of them is counting it. <a href="/star-rangers/characters/tare/">Tare</a>, a reader of the ledgers of <a href="/star-rangers/lore/the-tally/">the Tally</a>, holds no role on the hull: she is carried. She begins with the air, as a count does, and goes on to the water, the stores and the hours. It is the summer of 2839.
</p>
<p class="page-intro">
  The air comes out even. The stores do not, and nobody aboard can give her the figure. <a href="/star-rangers/characters/tove-strand/">Tove Strand</a>, who flies by eye, begins to hear what the reader's short questions leave out. One chapter, and a whole short story: it begins with a count made from a chair and ends with the hull's books opened.
</p>

{% set seasonNumber = "19" %}
{% set episodeNumber = "4" %}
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
