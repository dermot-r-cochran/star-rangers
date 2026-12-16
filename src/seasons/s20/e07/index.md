---
layout: base.njk
title: "Episode 7"
eleventyComputed:
  description: "Chapters in Season 20, Episode 7 of {{ site.name }}."
permalink: /seasons/s20/e07/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s20/">Season 20</a></li>
    <li aria-current="page">Episode 7</li>
  </ol>
</nav>

<h1 class="page-title">Season 20 · Episode 7</h1>
<p class="page-intro">
  The sitting, and then the ground. When the last of the parish returns is in, the bench at Chipping Aldbury sits once to hear the year read: each parish's return, and whatever was entered under that parish since the last reading. The clerk of returns reads it, and anybody named in an entry may ask to have it in full. Netherwold is first in the Book. Under it is the finding of a year ago about a field wall, and when the clerk has read it the Detective of the shelf is on her feet.
</p>
<p class="page-intro">
  The second chapter is at Netherwold in the back end, where a wall is going up with more people than the work can use, and then at the clerk's table in the long room, where the year's box is made up and tied. Two chapters, and a whole short story: it begins with the last return coming up the stair and ends with the Book laid back on its desk.
</p>

{% set seasonNumber = "20" %}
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
  <p class="page-intro">This edition carries no chapters of this episode.</p>
{% endif %}

{% include "episode-nav.njk" %}
