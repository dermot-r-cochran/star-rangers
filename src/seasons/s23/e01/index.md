---
layout: base.njk
title: "Episode 1"
eleventyComputed:
  description: "Chapters in Season 23, Episode 1 of {{ site.name }}."
permalink: /seasons/s23/e01/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s23/">Season 23</a></li>
    <li aria-current="page">Episode 1</li>
  </ol>
</nav>

<h1 class="page-title">Season 23 · Episode 1</h1>
<p class="page-intro">
  A file with one part written and two left empty. A classifier of the <a href="/star-rangers/lore/cerebraun-hegemony/">Hegemony's</a> survey service comes to <a href="/star-rangers/lore/halyx-relay-station/">Halyx Relay Station</a> to supply what the standing reading on humans has survived and what would unseat it, and meets humans in a corridor before meeting anyone else.
</p>
<p class="page-intro">
  Four chapters, and a whole short story. It begins with a page pulled from a teaching set and ends in a human's room, with a minute given to a stream nobody expects anything from.
</p>

{% set seasonNumber = "23" %}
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
  {% set emptyKind = "episode" %}{% include "season-empty.njk" %}
{% endif %}

{% include "episode-nav.njk" %}
