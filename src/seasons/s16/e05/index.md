---
layout: base.njk
title: "Episode 5"
eleventyComputed:
  description: "Chapters in Season 16, Episode 5 of {{ site.name }}."
permalink: /seasons/s16/e05/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s16/">Season 16</a></li>
    <li aria-current="page">Episode 5</li>
  </ol>
</nav>

<h1 class="page-title">Season 16 · Episode 5</h1>
<p class="page-intro">
  The survey side, in its fifth year on the ground, on four shifts near the end of it. Egede has a list of everything the party ever brought to Fliade, with the day it came, because of the rule for this world: nothing is brought here that cannot be taken away again. Now the list gets a second column, and every line on it is found, and looked at, and ticked or marked for the last shift.
</p>
<p class="page-intro">
  Then Egede brings the survey lead the one count on the station that has no second column, and reads back an objection from the second year. Ferrant is asked about an afternoon's work she once promised. And Egede has to name a thing that has been owed for most of a year. One chapter, and a whole short story, with a knock on every morning of it.
</p>

{% set seasonNumber = "16" %}
{% set episodeNumber = "5" %}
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
