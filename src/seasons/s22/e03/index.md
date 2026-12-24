---
layout: base.njk
title: "Episode 3"
eleventyComputed:
  description: "Chapters in Season 22, Episode 3 of {{ site.name }}."
permalink: /seasons/s22/e03/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s22/">Season 22</a></li>
    <li aria-current="page">Episode 3</li>
  </ol>
</nav>

<h1 class="page-title">Season 22 · Episode 3</h1>
<p class="page-intro">
  A place. On the terrace in the cloud stands a room that the party's physician built nine years ago for the carriers who come down off the cold plains: warm, wet and heavy, like the air at the bottom of the wall, and cleaned of every trace. No carrier has ever gone in.
</p>
<p class="page-intro">
  One chapter, and a whole short story: it begins with the room being wiped down and ends at its door. Between them a carrier from another sea comes as far as that door, asks one question, and goes to sit in the rain, and the physician asks the interpreter how a thing is given to a stranger here.
</p>

{% set seasonNumber = "22" %}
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
  {% set emptyKind = "episode" %}{% include "season-empty.njk" %}
{% endif %}

{% include "episode-nav.njk" %}
