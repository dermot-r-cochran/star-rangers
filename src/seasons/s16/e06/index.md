---
layout: base.njk
title: "Episode 6"
eleventyComputed:
  description: "Chapters in Season 16, Episode 6 of {{ site.name }}."
permalink: /seasons/s16/e06/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s16/">Season 16</a></li>
    <li aria-current="page">Episode 6</li>
  </ol>
</nav>

<h1 class="page-title">Season 16 · Episode 6</h1>
<p class="page-intro">
  The deep side, in the survey's fifth year on the ground. The up-people's loud goes up the long passage at the end of a working time, as it does. Then it comes down again, with more things falling in it than there have been since the up-people first came, and nobody comes to the crack. It does the same at the next working time, and the one after. The warm argues it. Went-Round goes round it. Nobody below the roof knows what the loud is, and one of them has stood in it.
</p>
<p class="page-intro">
  The small ones put carrying into their game, and cannot agree which way the up-people carry, so they do both. The newest one sleeps through a stone. And Stone-First-Who-Waited goes up to the line before the working time, the slow way, with a stone moved at the top. One chapter, and a whole short story, with a knock at the start of every working time in it.
</p>

{% set seasonNumber = "16" %}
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
