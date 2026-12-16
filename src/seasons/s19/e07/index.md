---
layout: base.njk
title: "Episode 7"
eleventyComputed:
  description: "Chapters in Season 19, Episode 7 of {{ site.name }}."
permalink: /seasons/s19/e07/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s19/">Season 19</a></li>
    <li aria-current="page">Episode 7</li>
  </ol>
</nav>

<h1 class="page-title">Season 19 · Episode 7</h1>
<p class="page-intro">
  The night, and then the landing. At the end of the evening meal on the last day of the leg home a <a href="/star-rangers/lore/knarr-line/">Knarr Line</a> hauler takes its drive down, four hundred and eighty days in from the mooring of <a href="/star-rangers/lore/the-tally/">the Tally</a>. It is the autumn of 2840. <a href="/star-rangers/characters/tare/">Tare</a>, a reader of the Tally's ledgers, asks to be shown a leaf that <a href="/star-rangers/characters/calla-brede/">Calla Brede</a> wrote on the first night out. She lays her own count of the leg beside it, a line at a time, and has to enter the difference. Then the engineer tells one.
</p>
<p class="page-intro">
  The second chapter is <a href="/star-rangers/lore/knarrheim/">Knarrheim</a>. The hull comes onto its collar late that night. In the forenoon of the next day the Survey Corps' reader begins to turn every leaf that the Survey wrote at the three showings of the ledgers, and is done an hour and more into the afternoon. Later that afternoon a Ranger files her return, and the senior pilot, <a href="/star-rangers/characters/tove-strand/">Tove Strand</a>, signs for the next leg. Two chapters, and a whole short story: it begins with a drive going down and ends with a signature.
</p>

{% set seasonNumber = "19" %}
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
  <p class="page-intro">This edition carries no chapters of this episode.</p>
{% endif %}

{% include "episode-nav.njk" %}
