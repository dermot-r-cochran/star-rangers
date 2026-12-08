---
layout: base.njk
title: "Episode 3"
eleventyComputed:
  description: "Chapters in Season 17, Episode 3 of {{ site.name }}."
permalink: /seasons/s17/e03/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s17/">Season 17</a></li>
    <li aria-current="page">Episode 3</li>
  </ol>
</nav>

<h1 class="page-title">Season 17 · Episode 3</h1>
<p class="page-intro">
  A watcher. <a href="/star-rangers/lore/antariksha/">Antariksha</a> posts what it is sent, in every language it has, and in the late winter of 2830 the task force's notice is on the wall at the foot of every lift: the dates, the raven, and a room six metres by four with a lift door in the short wall. It does not carry the name. <a href="/star-rangers/characters/alala/">Alala</a> flies the freight levels of both cylinders, over three hundred fronts that answer the measure, and on one lane the people who look up at her look next at a door.
</p>
<p class="page-intro">
  The room is Antariksha's to enter, and Detective <a href="/star-rangers/characters/gauri-kulkarni/">Gauri Kulkarni</a> of its trades desk goes in with a tape. Commander <a href="/star-rangers/characters/kai-larsen/">Kai Larsen</a> stands at the door, takes nothing, and reads what the bureau took in an interpreter's rendering. The halves go down and the seam goes up. On Halcyon, Detective <a href="/star-rangers/characters/caetano-brandt/">Caetano Brandt</a> has a casing to see opened, and something to tell the unit that is not a question. One chapter, and a whole short story: it begins with a door seen from above, and ends with that door described to the one thing that had only ever been behind it.
</p>

{% set seasonNumber = "17" %}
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
