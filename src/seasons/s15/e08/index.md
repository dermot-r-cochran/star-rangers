---
layout: base.njk
title: "Episode 8"
eleventyComputed:
  description: "Chapters in Season 15, Episode 8 of {{ site.name }}."
permalink: /seasons/s15/e08/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s15/">Season 15</a></li>
    <li aria-current="page">Episode 8</li>
  </ol>
</nav>

<h1 class="page-title">Season 15 · Episode 8</h1>
<p class="page-intro">
  A later year again, on the hill. Tobble still counts the seats from the wall, and enters the count. Past the wall the young ground lies in named places, and he has kept out of them on a ground of his own. Then a figure taken at the gold comes the same on nine mornings. He goes out to see who holds the nearest place, and then down to the stores, for a line of the ship's log that he has read on a great many nights.
</p>
<p class="page-intro">
  One chapter, in a year the record does not number: the wall and the young ground, the table, and the stores. It is a coda to the season, and it is read after the seven episodes before it.
</p>

{% set seasonNumber = "15" %}
{% set episodeNumber = "8" %}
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
