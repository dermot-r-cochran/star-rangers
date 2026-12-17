---
layout: base.njk
title: "The Dark Register"
description: "The Dark Register storyline thread — a Survey Corps contact party at the far end of one drift route, standing off on open rock from a stand of tall stems on a light world, told from the party's side."
permalink: /threads/dark-register/
---
<nav class="chapter-breadcrumb" aria-label="Thread location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/threads/">Threads</a></li>
    <li aria-current="page">The Dark Register</li>
  </ol>
</nav>

<h1 class="page-title">The Dark Register</h1>
<p class="page-intro">
  The <a href="/star-rangers/lore/star-rangers-survey-corps/">Survey Corps</a> is trained that a people may not look like one until somebody has talked to them, and that the talking takes as long as it takes. This thread follows a contact party at the far end of one drift route: four people on open rock, standing off from a stand of tall stems on a light world, with a hull in orbit and a route home that is certified as of a date. It is told from the party's side.
</p>
<p class="page-intro">
  Its first season, <em>The Measure</em>, opens in the early spring of 2842 on the mapping pass's page for the world, read on the last morning aboard. The party goes down, sets its camp, and waits. Nobody is in danger and nobody is in the wrong. The thread stands alone, and a reader needs nothing from any other.
</p>

{% set threadId = "dark-register" %}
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
