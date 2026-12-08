---
layout: base.njk
title: "Episode 3"
eleventyComputed:
  description: "Chapters in Season 18, Episode 3 of {{ site.name }}."
permalink: /seasons/s18/e03/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s18/">Season 18</a></li>
    <li aria-current="page">Episode 3</li>
  </ol>
</nav>

<h1 class="page-title">Season 18 · Episode 3</h1>
<p class="page-intro">
  A night in the vigil room, seen from the second chair. It is early autumn, and the closing count is at its eighty-eighth night. <a href="/star-rangers/characters/orsava/">Orsava</a>, the count's analyst, has sat every one of them beside whoever in the house had the night, and by now she knows the sitters by how they sit. Tonight the turn has come round to the keeper, <a href="/star-rangers/characters/maire-aireach/">Máire Aireach</a>.
</p>
<p class="page-intro">
  One chapter, and a whole short story: it begins at lamp-lighting and ends at first light, with the book crossing the yard to the day. Near morning the analyst asks the keeper one question, and the keeper answers it.
</p>

{% set seasonNumber = "18" %}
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
