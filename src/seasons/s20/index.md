---
layout: base.njk
title: "Season 20"
eleventyComputed:
  description: "Episodes and chapters in Season 20 of {{ site.name }}."
permalink: /seasons/s20/
---
<nav class="chapter-breadcrumb" aria-label="Season location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li aria-current="page">Season 20</li>
  </ol>
</nav>

<h1 class="page-title">Season 20</h1>
<p class="page-intro">
  The first season of New Cotswolds, <em>The Return Book</em>. <a href="/star-rangers/lore/new-cotswolds/">New Cotswolds</a> is a limestone farming country in another galaxy, and the Archive's file on it stops with the last hull to come back. This season is told from inside the country, from 2826 into 2827, by people the Archive has no means of knowing. They call it the shelf. It has one Detective, Anna Holloway, and what she finds is entered at the bench in a book of returns.
</p>
<p class="page-intro">
  Episode 1 opens at work, at first light, after harvest. A waller of Netherwold is putting back a length of field wall that came down in the night. His neighbour's field has measured short against the survey by a stride, along the whole of that wall, and the constable has sent it up. The Detective walks the ground and hears them both.
</p>
<p class="page-intro">
  Episode 2 opens on a document: a will, read aloud at the Ambrey. It leaves a field to kin at home, and the bench has to say what is done with a field whose owner nobody on the shelf can reach.
</p>
<p class="page-intro">
  Episode 3 opens on a watcher: somebody trims a lamp at dusk in a shelter that nobody keeps. Lamp oil has counted short at Sheercombe quarry, and the Detective follows it over the wold to Coldharbour and asks what the light is for.
</p>
<p class="page-intro">
  Episode 4 opens on a custom: mending day, when the shelf's machines are walked in to Chipping Aldbury and called by name. A part is missing from the mending store, and the Detective asks her own house's yard machine what it has of the day the fourth hull left.
</p>
<p class="page-intro">
  Episode 5 opens on the strange thing itself: a child at Aldbury Parva points at the light over the wold and asks the oldest woman on the shelf which part of it she came from. Two parishes need a stone that is gone, she saw it set when she was about four, and the Detective goes to ask her where it stood.
</p>
<p class="page-intro">
  Episode 6 opens on a place: the Netherwold wall of Episode 1, a year on, in rain, rebuilt a stride up the hill on the survey line. The Detective has seen the new landing stone set that morning, and comes home by Netherwold, sent by nobody. She reads the footing of the old wall, which was left in the ground. That evening the clerk of returns, going through Netherwold's parish return at the bench, turns up the entry of a year ago. The same evening, when it is all but dark, the Detective goes to the waller's door, before she has gone to the bench.
</p>
<p class="page-intro">
  Episode 7 opens at the sitting: the reading of the returns, which the bench holds once, when the last parish return is in. The clerk reads the year aloud, parish by parish, and Netherwold is first. When the entry of a year ago has been read, the Detective stands and speaks to it, and the waller asks for what he is entitled to ask for. The bench then says what is to be done about the boundary. The second chapter is the ground: the wall at Netherwold in the back end, with more hands to it than it needs, and after it the clerk of returns, who ties the year's box and carries the Book back to its desk. It is the end of the season.
</p>
<p class="thread-badge">Part of <a href="/star-rangers/threads/{{ (20 | threadForSeason).id }}/">{{ (20 | threadForSeason).name }}</a></p>

{% set seasonNumber = "20" %}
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
          <a href="/star-rangers/seasons/s20/e{{ chapter.data.episode | zeroPad }}/">Episode {{ chapter.data.episode }}</a>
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
