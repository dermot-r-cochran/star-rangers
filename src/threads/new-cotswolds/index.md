---
layout: base.njk
title: "New Cotswolds"
description: "The New Cotswolds storyline thread — a limestone farming country in another galaxy, past the end of the Archive's file, told from inside by the people who live there."
permalink: /threads/new-cotswolds/
---
<nav class="chapter-breadcrumb" aria-label="Thread location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/threads/">Threads</a></li>
    <li aria-current="page">New Cotswolds</li>
  </ol>
</nav>

<h1 class="page-title">New Cotswolds</h1>
<p class="page-intro">
  <a href="/star-rangers/lore/new-cotswolds/">New Cotswolds</a> is a human farming country of limestone villages in another galaxy, at the far end of a single corridor. News leaves it no faster than a hull can carry it, and the Archive's file stops with the last hull that came back. This thread is set past the end of that file. It is told from inside the country, by the people who live there, and they call it the shelf. Nothing in it is known to the Archive.
</p>
<p class="page-intro">
  Its first season, <em>The Return Book</em>, opens in 2826, after harvest, with a waller of Netherwold laying a course of stone at first light. The shelf has one Detective, Anna Holloway of Stow Ambrey. A parish constable sends her what a neighbour cannot settle, and what she finds is entered at the bench at Chipping Aldbury. The matters are small ones. The thread stands alone, and a reader needs nothing from any other.
</p>

{% set threadId = "new-cotswolds" %}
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
