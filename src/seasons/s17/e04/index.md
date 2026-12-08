---
layout: base.njk
title: "Episode 4"
eleventyComputed:
  description: "Chapters in Season 17, Episode 4 of {{ site.name }}."
permalink: /seasons/s17/e04/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s17/">Season 17</a></li>
    <li aria-current="page">Episode 4</li>
  </ol>
</nav>

<h1 class="page-title">Season 17 · Episode 4</h1>
<p class="page-intro">
  A place at work. In the referral room of <a href="/star-rangers/lore/antariksha/">Antariksha</a>'s bureau, Detective <a href="/star-rangers/characters/gauri-kulkarni/">Gauri Kulkarni</a> writes her sheet of particulars in two columns: what is said, and what it has been held against. The case against the holder of a bench on the ninth lane fills both, from two habitats. One line does not, and she will not lay it. It rests on the bench's own recorder, and so does the answer that the recorder holds.
</p>
<p class="page-intro">
  Commander <a href="/star-rangers/characters/kai-larsen/">Kai Larsen</a> appended that answer to his referral and gave it no grade. A desk has now given it one, and he has no reply. A question goes to Halcyon on the liaison line, and Detective <a href="/star-rangers/characters/caetano-brandt/">Caetano Brandt</a> reads it in the fourth bay to what is held there. One chapter, and a whole short story: it begins with a column that has never been left empty, and ends with a line ruled under one.
</p>

{% set seasonNumber = "17" %}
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
