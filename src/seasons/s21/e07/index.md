---
layout: base.njk
title: "Episode 7"
eleventyComputed:
  description: "Chapters in Season 21, Episode 7 of {{ site.name }}."
permalink: /seasons/s21/e07/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s21/">Season 21</a></li>
    <li aria-current="page">Episode 7</li>
  </ol>
</nav>

<h1 class="page-title">Season 21 · Episode 7</h1>
<p class="page-intro">
  A sentence. The desk has built the one thing it can build, of stretches that it has heard and cannot make, and the party's listener is asked to say it. On the fifty-fifth day the javelin is raised on its cradle and left standing, the four go out to the forward post for the night, and the sentence is said from the post's mark twice: once as the light goes, and once after dark.
</p>
<p class="page-intro">
  The second chapter is the five days after. No call comes from the line, the post and the camp are struck, and on the sixtieth morning the navigator sounds the stand's own count once more on the horn. Two chapters, and a whole short story: it begins with three strips of sheet on a table and ends with the javelin thrown, on the morning after the fifth night. They close the season.
</p>

{% set seasonNumber = "21" %}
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
