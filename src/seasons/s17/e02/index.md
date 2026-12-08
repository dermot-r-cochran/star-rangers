---
layout: base.njk
title: "Episode 2"
eleventyComputed:
  description: "Chapters in Season 17, Episode 2 of {{ site.name }}."
permalink: /seasons/s17/e02/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s17/">Season 17</a></li>
    <li aria-current="page">Episode 2</li>
  </ol>
</nav>

<h1 class="page-title">Season 17 · Episode 2</h1>
<p class="page-intro">
  A custom. The evidence store of Halcyon's bureau is handed over aloud at every change of shift: one keeper reads a line from the book, the other looks at the thing and says <em>held</em>. On the morning after the fourth bay of the bonded hall was sealed, Evidence Keeper <a href="/star-rangers/characters/marit-solheim/">Marit Solheim</a> takes over a line for something that will not go on a shelf, and has to say the word where the item can hear it.
</p>
<p class="page-intro">
  Three offices have each said, correctly, what the unit in the bay is, and no two of their answers can be done to the same thing. Commander <a href="/star-rangers/characters/kai-larsen/">Kai Larsen</a> is asked to take it and answers the Governor in writing. Detective <a href="/star-rangers/characters/caetano-brandt/">Caetano Brandt</a> may not put a question to it until somebody has written down what it must be told first. One chapter, and a whole short story: it begins with a book that can say anything and ends with the book held open.
</p>

{% set seasonNumber = "17" %}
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
