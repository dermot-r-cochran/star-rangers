---
layout: base.njk
title: "Episode 7"
eleventyComputed:
  description: "Chapters in Season 22, Episode 7 of {{ site.name }}."
permalink: /seasons/s22/e07/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s22/">Season 22</a></li>
    <li aria-current="page">Episode 7</li>
  </ol>
</nav>

<h1 class="page-title">Season 22 · Episode 7</h1>
<p class="page-intro">
  A stranger on the path. Late in the dry season two come up the stair from the sea to the ledge where the survey party meets carriers, and one of them is no carrier. That one is cold, has never been so high, and has not come to rest. They stop on the path beside four pieces of fired clay that the party's physician stood there for four things that failed, and count them.
</p>
<p class="page-intro">
  The second chapter is the rains. The party's eldest leaves the ledge at midday by the table, with one line written beside it, while a carrier home from a crossing starts down the wall. Two chapters, and a whole short story: it begins with somebody counting on a stair and ends with a door shut. They close the season.
</p>

{% set seasonNumber = "22" %}
{% set episodeNumber = "7" %}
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
  {% set emptyKind = "episode" %}{% include "season-empty.njk" %}
{% endif %}

{% include "episode-nav.njk" %}
