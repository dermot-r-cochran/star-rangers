---
layout: base.njk
title: "The Fifth Millennium"
description: "The Fifth Millennium storyline thread — another time, 4275 UCSD: a survey party on the cold plains of a dry world, and the carriers it meets at a ledge in the cloud."
permalink: /threads/fifth-millennium/
---
<nav class="chapter-breadcrumb" aria-label="Thread location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/threads/">Threads</a></li>
    <li aria-current="page">The Fifth Millennium</li>
  </ol>
</nav>

<h1 class="page-title">The Fifth Millennium</h1>
<p class="page-intro">
  This thread is set in another time: 4275 UCSD, more than fourteen centuries after the present of every other thread on this site. Nobody in it has appeared before. What the other threads call the present is its distant past, and nothing in them looks forward to it.
</p>
<p class="page-intro">
  Its first season, <em>A Half Abroad</em>, is set on a dry world whose seas lie on the floors of deep basins. A survey party keeps a camp on the cold plains above one of them, and at a ledge in the cloud it meets the carriers of the people who live below. It opens in the wet season, on a carrier who watches a visitor stop on the stair. Nobody is in danger and nobody is in the wrong. The thread stands alone, and a reader needs nothing from any other.
</p>

{% set threadId = "fifth-millennium" %}
{% set allChapters = collections.chapters %}
{% set multiSeason = (allChapters | seasonsInThread(threadId) | length) > 1 %}
{% set hasThreadChapters = false %}
{% set currentSeason = -1 %}
{% for chapter in allChapters %}
  {%- if (chapter.data.season | threadForSeason).id == threadId -%}
    {%- if not hasThreadChapters %}{% set hasThreadChapters = true %}{% endif -%}
    {%- if chapter.data.season != currentSeason -%}
      {%- if currentSeason != -1 %}</ul></div>{% endif -%}
      {%- set currentSeason = chapter.data.season -%}
      <div class="season-block">
        {%- if multiSeason -%}
        <h2 class="season-block__title">
          <a href="/star-rangers/seasons/s{{ currentSeason | zeroPad }}/">{{ currentSeason | seasonLabel }}</a>
        </h2>
        {%- endif -%}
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
{% if hasThreadChapters %}
  </ul></div>
{% else %}
  {% include "thread-empty.njk" %}
{% endif %}
