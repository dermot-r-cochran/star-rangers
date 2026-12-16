---
layout: base.njk
title: "Episode 6"
eleventyComputed:
  description: "Chapters in Season 20, Episode 6 of {{ site.name }}."
permalink: /seasons/s20/e06/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s20/">Season 20</a></li>
    <li aria-current="page">Episode 6</li>
  </ol>
</nav>

<h1 class="page-title">Season 20 · Episode 6</h1>
<p class="page-intro">
  A place. The field wall at Netherwold, a year after the finding, in rain. It stands a stride further up the hill, rebuilt on the survey line as the bench ordered, and the footing of the old wall lies open along its foot. The Detective of the shelf has been at the Landing to see the new stone set. Nobody has sent her to the wall. She comes home by it, and kneels to the old course.
</p>
<p class="page-intro">
  One chapter, and a whole short story: it begins with a wall that is two colours in the rain and ends at a door in Netherwold, with a question asked.
</p>

{% set seasonNumber = "20" %}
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
  <p class="page-intro">This edition carries no chapters of this episode.</p>
{% endif %}

{% include "episode-nav.njk" %}
