---
layout: base.njk
title: "Episode 4"
eleventyComputed:
  description: "Chapters in Season 22, Episode 4 of {{ site.name }}."
permalink: /seasons/s22/e04/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s22/">Season 22</a></li>
    <li aria-current="page">Episode 4</li>
  </ol>
</nav>

<h1 class="page-title">Season 22 · Episode 4</h1>
<p class="page-intro">
  At work. The morning after a climb, the party's physician sits at her bench with the table: the one sheet by which everyone comes up the stair from the heavy air of the terrace to the thin air of the plains. The party's eldest came up by it yesterday, after forty-three days in the cloud, and kept every halt. She has woken with a shoulder that a day under pressure mends.
</p>
<p class="page-intro">
  One chapter, and a whole short story: it begins with a sheet that has never failed and ends with one sentence said in a speech its speaker does not have. Between them the physician works out why, and cannot finish, and a carrier comes down off the plains and asks after the one who is missing from the ledge.
</p>

{% set seasonNumber = "22" %}
{% set episodeNumber = "4" %}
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
