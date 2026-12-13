---
layout: base.njk
title: "Season 7"
eleventyComputed:
  description: "Episodes and chapters in Season 7 of {{ site.name }}."
permalink: /seasons/s07/
---
<nav class="chapter-breadcrumb" aria-label="Season location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li aria-current="page">Season 7</li>
  </ol>
</nav>

<h1 class="page-title">Season 7</h1>
<p class="page-intro">
  The file Season 6 could not close comes due. The climax is not a fight, and this page will not tell you what it is instead — only that precision, not force, is the instrument everything turns on. Season 7 follows what help looks like when nobody is allowed to decide what a person's story means except her.
</p>
<p class="page-intro">
  The season this site works hardest not to spoil: read Seasons 5 and 6 first, and ideally Season 1 before those. Expect every register the series has used — procedural, testimonial, and something older — asked to hold together at once, and an ending that keeps the record's first promise: one history, many witnesses, and nobody's meaning assigned for them. The Dock Seven file stays open; <a href="/star-rangers/seasons/s15/">Season 15</a> returns to the boundary desk.
</p>
<p class="page-intro">
  Episodes 2 to 7 stay on the station through the year after the account was sent: the Council answers with a receipt and one question; Rook-7 asks to be reconciled; a Cadet takes the Dock Seven reading alone; counsel comes back for the note she never got; the funeral is held and the afternoon watch begins on time; and a year on, one working day, a shift sheet and a form that wants a date close the season.
</p>
<p class="thread-badge">Part of <a href="/star-rangers/threads/{{ (7 | threadForSeason).id }}/">{{ (7 | threadForSeason).name }}</a></p>

{% set seasonNumber = "7" %}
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
          <a href="/star-rangers/seasons/s07/e{{ chapter.data.episode | zeroPad }}/">Episode {{ chapter.data.episode }}</a>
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
  <p class="page-intro">This edition carries no chapters of this season.</p>
{% endif %}

{% include "season-nav.njk" %}
