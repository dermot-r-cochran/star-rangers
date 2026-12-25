---
layout: base.njk
title: "Episode 5"
eleventyComputed:
  description: "Chapters in Season 22, Episode 5 of {{ site.name }}."
permalink: /seasons/s22/e05/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s22/">Season 22</a></li>
    <li aria-current="page">Episode 5</li>
  </ol>
</nav>

<h1 class="page-title">Season 22 · Episode 5</h1>
<p class="page-intro">
  A custom. The dry season has come, and the cloud has thinned on the terrace where the survey party meets the carriers. In the wet the party's physician told a carrier, in the carrier's own speech, that the table by which her people climb had failed. Something is owed on a thing said that way, and nobody in the party has seen it made.
</p>
<p class="page-intro">
  One chapter, and a whole short story: it begins with a carrier looking up at a bare ledge and ends with four pieces of fired clay standing on it. Between them the carrier presses a piece of their own, slowly, where it can be watched, and will not press anyone else's; the physician loses her first piece in the fire; and the party's eldest comes down the stair, on her own terms, to be handed the part that is hers.
</p>

{% set seasonNumber = "22" %}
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
  {% set emptyKind = "episode" %}{% include "season-empty.njk" %}
{% endif %}

{% include "episode-nav.njk" %}
