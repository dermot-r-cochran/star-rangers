---
layout: base.njk
title: "Episode 2"
eleventyComputed:
  description: "Chapters in Season 24, Episode 2 of {{ site.name }}."
permalink: /seasons/s24/e02/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s24/">Season 24</a></li>
    <li aria-current="page">Episode 2</li>
  </ol>
</nav>

<h1 class="page-title">Season 24 · Episode 2</h1>
<p class="page-intro">
  A house in <a href="/star-rangers/lore/venice/">Venice</a> with a stair of nineteen treads, in the early winter. Flavia Zennaro has taken a learner, and it is his first week. Nives Ghezzo is on the stair, and she said in the summer what a learner does.
</p>
<p class="page-intro">
  One chapter, and a whole short story. It begins on a Monday with an hour over a door edge, and ends on the Thursday with a latch.
</p>

{% set seasonNumber = "24" %}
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
  {% set emptyKind = "episode" %}{% include "season-empty.njk" %}
{% endif %}

{% include "episode-nav.njk" %}
