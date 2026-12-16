---
layout: base.njk
title: "Episode 1"
eleventyComputed:
  description: "Chapters in Season 20, Episode 1 of {{ site.name }}."
permalink: /seasons/s20/e01/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s20/">Season 20</a></li>
    <li aria-current="page">Episode 1</li>
  </ol>
</nav>

<h1 class="page-title">Season 20 · Episode 1</h1>
<p class="page-intro">
  Work. Rain in the night has brought down four strides of a field wall at Netherwold, and the waller who keeps it has the footing clear before it is light. His neighbour's field has measured short against the survey, by a stride, the whole length of that wall. Neither of them wanted it sent up. The constable could not settle it, and so the Detective of the shelf is coming up the lane.
</p>
<p class="page-intro">
  One chapter, and a whole short story: it begins with a course of stone laid at first light and ends with a finding entered at the bench, twice.
</p>

{% set seasonNumber = "20" %}
{% set episodeNumber = "1" %}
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
