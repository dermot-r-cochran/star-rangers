---
layout: base.njk
title: "Episode 2"
eleventyComputed:
  description: "Chapters in Season 22, Episode 2 of {{ site.name }}."
permalink: /seasons/s22/e02/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s22/">Season 22</a></li>
    <li aria-current="page">Episode 2</li>
  </ol>
</nav>

<h1 class="page-title">Season 22 · Episode 2</h1>
<p class="page-intro">
  A document. A letter comes by light to the camp on the plains: the Oversight Council's reply, four years old, to a question the party sent nine years ago, when it had met two of the world's people on one day and could not yet say a word to either.
</p>
<p class="page-intro">
  One chapter, and a whole short story: it begins with the letter and ends with the answer to it. Between them the master of the vessel reads it for what it asks, the party's keeper reads it for what it stands on, and a second letter, which came with it, turns out to be about a roof and a ferry.
</p>

{% set seasonNumber = "22" %}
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
