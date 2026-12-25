---
layout: base.njk
title: "Episode 6"
eleventyComputed:
  description: "Chapters in Season 22, Episode 6 of {{ site.name }}."
permalink: /seasons/s22/e06/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s22/">Season 22</a></li>
    <li aria-current="page">Episode 6</li>
  </ol>
</nav>

<h1 class="page-title">Season 22 · Episode 6</h1>
<p class="page-intro">
  An object. A piece of fired clay lies on the keeper's table in the survey camp on the plains, in the middle of the night. It is half of a piece that the party's physician pressed for a failure of her own, and it was handed to the party's eldest, who has carried it up the wall and does not yet know where a person keeps one.
</p>
<p class="page-intro">
  One chapter, and a whole short story: it begins with the keeper reading by a lamp and ends with the lamp put out. Between them she goes through the record that came with the vessel, for anything else the party ought to show, and finds what she had always taken for housekeeping. At first light the eldest wakes, and is asked about the one rule in that record with nothing beside it.
</p>

{% set seasonNumber = "22" %}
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
  {% set emptyKind = "episode" %}{% include "season-empty.njk" %}
{% endif %}

{% include "episode-nav.njk" %}
