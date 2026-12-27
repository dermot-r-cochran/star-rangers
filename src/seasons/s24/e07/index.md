---
layout: base.njk
title: "Episode 7"
eleventyComputed:
  description: "Chapters in Season 24, Episode 7 of {{ site.name }}."
permalink: /seasons/s24/e07/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s24/">Season 24</a></li>
    <li aria-current="page">Episode 7</li>
  </ol>
</nav>

<h1 class="page-title">Season 24 · Episode 7</h1>
<p class="page-intro">
  The early autumn, a year on, in <a href="/star-rangers/lore/venice/">Venice</a>. The coffee is at Orsola's kitchen table again. The street door of her house is Flavia Zennaro's learner's, from the doorstep, and he has measured it for a whole day. Orsola asks Flavia what is wrong with it, as she has asked her about everything in that house for seventeen years.
</p>
<p class="page-intro">
  The second chapter is the next day, on the stair inside that door and then at the bench. Two chapters, and a whole short story: it begins with a question at a table and ends with a slate coming off a hip. They close the season.
</p>

{% set seasonNumber = "24" %}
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
