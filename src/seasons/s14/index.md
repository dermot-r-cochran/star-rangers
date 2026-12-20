---
layout: base.njk
title: "Season 14"
eleventyComputed:
  description: "Episodes and chapters in Season 14 of {{ site.name }}."
permalink: /seasons/s14/
---
<nav class="chapter-breadcrumb" aria-label="Season location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li aria-current="page">Season 14</li>
  </ol>
</nav>

<h1 class="page-title">Season 14</h1>
<p class="page-intro">
  Below the roof, another year on. Season 14 is the third season of the Below the Roof thread: the Told of <a href="/star-rangers/lore/planets/fliade/">Fliade</a> in the warm deep, in the survey's fourth year on the ground, deciding that the up-people have earned a telling. Written for the child reader.
</p>
<p class="page-intro">
  A season that stands alone, though a reader of <a href="/star-rangers/seasons/s11/">Season 11</a> and <a href="/star-rangers/seasons/s12/">Season 12</a> will know the line, the stones on it, and the rule that a telling is not yours until somebody has heard it. The line goes on in <a href="/star-rangers/seasons/s16/">Season 16</a>.
</p>
<p class="page-intro">
  Episodes 3 to 6 alternate the sides through the fourth year: the old one who found the far side; four mornings with a seventeen-word order; a newest one told a thing whole; and a new part for a channel that is not broken. Episode 7 closes the season late in the year, when each side goes back to the oldest thing it holds about the other and the first telling of the thread is told again without a word of it moving.
</p>
<p class="thread-badge">Part of <a href="/star-rangers/threads/{{ (14 | threadForSeason).id }}/">{{ (14 | threadForSeason).name }}</a></p>

{% set seasonNumber = "14" %}
{% include "season-portraits.njk" %}
{% set hasSeasonChapters = false %}
{% set currentEpisode = "" %}
{% for chapter in collections.chapters %}
  {%- if (chapter.data.season ~ "") == seasonNumber -%}
    {%- if not hasSeasonChapters %}{% set hasSeasonChapters = true %}{% endif -%}
    {%- set episodeValue = chapter.data.episode ~ "" -%}
    {%- if episodeValue != currentEpisode -%}
      {%- if currentEpisode %}</ul></div>{% endif -%}
      {%- set currentEpisode = episodeValue -%}
      <div class="season-block">
        <h2 class="season-block__title">
          <a href="/star-rangers/seasons/s14/e{{ chapter.data.episode | zeroPad }}/">Episode {{ chapter.data.episode }}</a>
        </h2>
        <ul class="chapter-list" role="list">
    {%- endif -%}
          <li class="chapter-list__item">
            <a href="/star-rangers{{ chapter.url }}">
              <span class="chapter-list__code">{{ chapter.data.id | upper }}</span>
              <span class="chapter-list__title">{{ chapter.data.title }}</span>{%- set mins = chapter | readingMinutes -%}{% if mins %}<span class="chapter-list__time">about {{ mins }} min</span>{% endif %}
              {%- if chapter.data.location -%}
              <span class="chapter-list__loc">{{ chapter.data.location }}</span>
              {%- endif -%}
            </a>
          </li>
  {%- endif -%}
{% endfor %}
{% if hasSeasonChapters %}
  </ul></div>
{% else %}
  {% set emptyKind = "season" %}{% include "season-empty.njk" %}
{% endif %}

{% include "season-nav.njk" %}
